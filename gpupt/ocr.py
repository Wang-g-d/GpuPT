"""Offline OCR drafts. Keep the original line geometry available for manual review."""

import argparse
from dataclasses import asdict, dataclass
import io
import json
from pathlib import Path
import re
import sys

from .decisions import parse_input
from .protocol import TAGS


@dataclass(frozen=True)
class OCRLine:
    text: str
    score: float
    box: tuple[int, int, int, int]


@dataclass
class OCRResult:
    text: str
    kind: str | None
    warnings: list[str]
    lines: list[OCRLine]
    valid: bool

    def as_dict(self):
        """JSONL-compatible draft. 'valid' checks structure, not OCR accuracy."""
        return dict(q=self.text, kind=self.kind, warnings=self.warnings,
                    lines=[asdict(line) for line in self.lines], valid=self.valid)


_QUESTION = re.compile(
    r"^\s*(?:(?:question|q)\s*(\d{1,4})\b[.:、)]?|第\s*(\d{1,4})\s*题[.:、]?|"
    r"(\d{1,4})\s*(?:[.．](?!\d)|[、)]))\s*", re.I
)
_NOTES = re.compile(
    r"(?:^|\s)(?:explanations?|solution|answer(?:\s+key)?|correct\s+answer|"
    r"(?:参考|正确)?答案|(?:答案|试题)?解析|解答)\s*(?:[:：]|$)", re.I
)
_LABEL = re.compile(
    r"(?:^|(?<=\s))(?:\(\s*([A-Z])\s*\)|([A-Z])(?:[.．、:：)]))\s*"
)
_TAG = re.compile(
    r"^[\[【(]?\s*(不定项(?:选择)?|单选|多选|select\s+one\s+or\s+more|"
    r"select\s+all\s+that\s+apply|select\s+one)(?:题)?\s*[.。:：]?\s*[\]】)]?\s*", re.I
)
_TYPES = {
    "单选": "single", "多选": "multi", "不定项": "variable", "不定项选择": "variable",
    "select one": "single", "select all that apply": "multi", "select one or more": "variable",
}
_PUNCT = str.maketrans("（）ＡＢＣＤＥ", "()ABCDE")
_SENSITIVE = re.compile(
    r"[&*<>!=_]|(?:cuda|threadIdx|blockDim|blockIdx)\w*|\b(?:NOT|EXCEPT)\b|"
    r"(?:\d[OlI]|[OlI]\d)|0[xX]\w+|不正确|错误的"
)


def _number(s):
    match = _QUESTION.match(s)
    return next((v for v in match.groups() if v), None) if match else None


def _tag(s):
    match = _TAG.match(s)
    if not match:
        return None, s
    label = " ".join(match[1].lower().split())
    return _TYPES[label], s[match.end():].strip()


def _section(lines, question, warnings):
    """Isolate a numbered item and exclude nearby answer keys before formatting."""
    parts = []
    current = []
    number = None
    ignore = False
    for line in lines:
        s = line.text.translate(_PUNCT).strip()
        if not s:
            continue
        n = _number(s)
        if n is not None:
            if current:
                parts.append((number, current))
            number, current, ignore = n, [], False
            s = _QUESTION.sub("", s, count=1)
        if ignore:
            continue
        if end := _NOTES.search(s):
            s, ignore = s[:end.start()].strip(), True
        if s:
            current.append(OCRLine(s, line.score, line.box))
    if current:
        parts.append((number, current))
    if question is not None:
        parts = [(n, group) for n, group in parts if n == str(question)]
        if not parts:
            raise ValueError(f"未识别到第 {question} 题，请检查题号或裁剪范围。")
    if not parts:
        raise ValueError("未识别到题干，请检查裁剪范围和清晰度。")
    if len(parts) > 1:
        warnings.append("识别到多个文本区，已选取一个题组。请核对或按题号重新选择。")
    # Prefer a group containing an A label, not headers or a preceding D fragment.
    for n, group in parts:
        if any(re.match(r"^(?:\(A\)|A[.．、:：)]|A$)", ln.text) for ln in group):
            return group
    return parts[0][1]


def _split_options(text):
    """Separate labels even when several options share a line. Leave code untouched."""
    matches = list(_LABEL.finditer(text))
    if not matches or (matches[0].start() and len(matches) < 2):
        return [text]
    # Avoid splitting at an isolated '(B)' in an option's prose.
    if len(matches) > 1:
        labels = "".join(m[1] or m[2] for m in matches)
        if labels not in "ABCDE":
            matches = matches[:1] if not matches[0].start() else []
    pieces = []
    last = 0
    for m in matches:
        if last < m.start() and text[last:m.start()].strip():
            pieces.append(text[last:m.start()].strip())
        pieces.append((m[1] or m[2]) + ".")
        last = m.end()
    if last < len(text):
        pieces.append(text[last:].strip())
    return pieces


def draft(lines, kind=None, question=None):
    """Build an editable question. Never infer a type from an answer or choice count."""
    if kind is not None and kind not in TAGS:
        raise ValueError("题型必须为 single、multi 或 variable。")
    warnings = []
    lines = _section(lines, question, warnings)
    detected, first = _tag(lines[0].text)
    if kind and detected and kind != detected:
        warnings.append("指定题型与图中题型不一致，已采用手动选择，请再次确认。")
    kind = kind or detected
    if not kind:
        warnings.append("题型未标明，请手动选择单选、多选或不定项。")
    rows = []
    sensitive = []
    for idx, line in enumerate(lines, 1):
        s = first if idx == 1 else line.text
        if not s:
            continue
        if line.score < 0.85:
            warnings.append(f"第 {idx} 行识别置信度偏低（{line.score:.0%}），请核对 {s[:32]}")
        if _SENSITIVE.search(s):
            sensitive.append(str(idx))
        if re.fullmatch("[A-E]", s):
            s += "."
        for token in _split_options(s):
            if re.fullmatch(r"[A-Z]\.", token):
                rows.append(token)
            elif rows and re.fullmatch(r"[A-Z]\.", rows[-1]):
                rows[-1] += " " + token
            else:
                rows.append(token)
    if sensitive:
        warnings.append("请对照原图核对运算符、标识符和否定词，涉及行 " + "、".join(sensitive))
    text = "\n".join(rows).strip()
    valid = False
    try:
        # Only validate the layout when the type is missing. The result stays invalid.
        parse_input(text, kind or "variable")
        valid = bool(kind) and not any(re.fullmatch(r"[A-Z]\.", s) for s in rows)
        if not valid and kind:
            warnings.append("有空选项，请对照原图补齐内容。")
    except ValueError as exc:
        warnings.append(f"请核对题干与连续选项 A 到 C/D/E（{exc}）。")
    return OCRResult(text, kind, warnings, lines, valid)


class OCR:
    """Reuse the bundled PP-OCRv4 CPU sessions across multiple images."""

    def __init__(self):
        self._engine = None

    def recognize(self, image, crop=None, kind=None, question=None):
        try:
            import numpy as np
            from PIL import Image, ImageOps
            from rapidocr_onnxruntime import RapidOCR
        except (ImportError, OSError) as exc:
            raise RuntimeError(
                "OCR 组件不可用。请先安装 python -m pip install -r requirements-ocr.txt"
            ) from exc
        try:
            if isinstance(image, (bytes, bytearray)):
                image = io.BytesIO(image)
            if not isinstance(image, Image.Image):
                image = Image.open(image)
            image = ImageOps.exif_transpose(image)
        except (OSError, TypeError, ValueError, Image.DecompressionBombError) as exc:
            raise ValueError("无法读取图片，请使用清晰的 JPEG、PNG 或 WebP 图片。") from exc
        left, top, right, bottom = crop if crop is not None else (0, 0, *image.size)
        if not (0 <= left < right <= image.width and 0 <= top < bottom <= image.height):
            raise ValueError("裁剪框必须位于图片内且具有正的宽度和高度。")
        region = image.crop((left, top, right, bottom)).convert("RGB")
        # RapidOCR expects OpenCV BGR arrays. No intermediate image files are written.
        pixels = np.ascontiguousarray(np.asarray(region)[:, :, ::-1])
        try:
            if self._engine is None:
                self._engine = RapidOCR(intra_op_num_threads=4, inter_op_num_threads=1)
            result, _ = self._engine(pixels)
        except Exception as exc:
            raise RuntimeError(f"本地 OCR 执行失败，{exc}") from exc
        lines = []
        for polygon, text, score in result or []:
            xs, ys = zip(*polygon)
            box = (int(min(xs)) + left, int(min(ys)) + top,
                   int(max(xs)) + left, int(max(ys)) + top)
            lines.append(OCRLine(str(text), float(score), box))
        return draft(lines, kind, question)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path, help="Local JPEG/PNG/WebP file")
    parser.add_argument("--kind", choices=TAGS, help="Manually confirm question type")
    parser.add_argument("--question", help="Select a printed question number")
    parser.add_argument("--crop", nargs=4, type=int, metavar=("LEFT", "TOP", "RIGHT", "BOTTOM"))
    parser.add_argument("--json", action="store_true", help="Include line boxes, scores and warnings")
    args = parser.parse_args(argv)
    try:
        result = OCR().recognize(args.image, args.crop, args.kind, args.question)
    except (OSError, RuntimeError, ValueError) as exc:
        parser.exit(2, f"gpupt-ocr: {exc}\n")
    if hasattr(sys.stdout, "reconfigure") and not sys.stdout.isatty():
        sys.stdout.reconfigure(encoding="utf-8")
    if args.json:
        print(json.dumps(result.as_dict(), ensure_ascii=False))
    else:
        for warning in result.warnings:
            print(warning, file=sys.stderr)
        prefix = TAGS[result.kind] + " " if result.kind else ""
        print(prefix + result.text)
    if not result.valid:
        parser.exit(2)


if __name__ == "__main__":
    main()
