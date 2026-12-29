"""Answer a single question or stream a JSON Lines file."""

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .decisions import parse_input
from .protocol import TAGS
from .router import MODES, NOTES_MODES, PROFILES, Router
from .vectors import add_notes_args, open_notes
from .runtime import add_runtime_args, open_runtime


def read_questions(stream, lines, kind):
    if not lines:
        yield parse_input(stream.read().lstrip("\ufeff"), kind, "1")
        return
    found = False
    for n, line in enumerate(stream, 1):
        line = line.lstrip("\ufeff").strip()
        if not line:
            continue
        found = True
        try:
            item = json.loads(line)
            if not isinstance(item, dict) or "q" not in item:
                raise ValueError("Expected an object containing q")
            yield parse_input(
                item["q"], item.get("kind", kind), str(item.get("uid", n))
            )
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Line {n}: {exc}") from exc
    if not found:
        raise ValueError("Empty input file")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="GpuPT | GPU programming multiple-choice practice"
    )
    parser.add_argument("--version", action="version", version=__version__)
    add_notes_args(parser)
    parser.add_argument(
        "--file", type=Path, help="UTF-8 text or JSON Lines file (default stdin)"
    )
    parser.add_argument(
        "--kind", choices=TAGS, help="Question type if not specified in input"
    )
    parser.add_argument(
        "--mode",
        choices=MODES,
        default="review",
        help="Default review. Use rules to skip model loading.",
    )
    parser.add_argument(
        "--profile",
        choices=PROFILES,
        default="original",
        help="Token budget (default original)",
    )
    parser.add_argument(
        "--jsonl", action="store_true", help="Read one JSON object per line"
    )
    parser.add_argument(
        "--letters", action="store_true", help="Output only selected letters or ?"
    )
    add_runtime_args(parser)
    args = parser.parse_args(argv)
    if args.notes and args.mode not in NOTES_MODES:
        parser.error("--notes requires one of these modes: " + ", ".join(NOTES_MODES))
    for stream in (sys.stdin, sys.stdout):
        if hasattr(stream, "reconfigure") and not stream.isatty():
            stream.reconfigure(encoding="utf-8")
    try:
        with open_runtime(args) as runtime:
            router = Router(runtime, args.profile, open_notes(args, runtime))
            stream = args.file.open(encoding="utf-8-sig") if args.file else sys.stdin
            try:
                for q in read_questions(stream, args.jsonl, args.kind):
                    result = router.answer(q, args.mode)
                    print(
                        (
                            (result["answer"] or "?")
                            if args.letters
                            else json.dumps(result, ensure_ascii=False, default=str)
                        ),
                        flush=True,
                    )
            finally:
                if args.file:
                    stream.close()
    except (ValueError, OSError, RuntimeError) as exc:
        parser.exit(2, f"gpupt: {exc}\n")


if __name__ == "__main__":
    main()
