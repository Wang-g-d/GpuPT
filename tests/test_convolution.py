"""Fresh single-point convolution cases, including unsupported conventions."""

import random
import unittest

from gpupt.decisions import parse_input
from gpupt.rules import solve


EN = (
    "Compute a 1D convolution on N = {3, 1, 6, 8} with mask M = {2, -1, 3}. "
    "What is the resulting P[0]? With stride 1, center alignment, zero padding "
    "at boundaries, mask non-flipping, and output spatial dimensions equal "
    "to input dimensions. Indexing starts from zero."
)
ZH = (
    "一维同尺寸卷积，输入N={3、1、6、8}，卷积核M={2、-1、3}。"
    "步长为1，中心对齐，边界补零，掩码不翻转，下标从0开始。求P[0]。"
)


def answer(stem, values=(9, 0, 5, -4), kind="single"):
    opts = "".join(f"\n{k}. {v}" for k, v in zip("ABCDE", values))
    return solve(parse_input(stem + opts, kind))["answer"]


class PointConvolutionTests(unittest.TestCase):
    def test_generated_inputs_and_option_rotation(self):
        rng = random.Random(24109)
        for size in (4, 9, 16):
            for width in (1, 3, 5):
                signal = [rng.randint(-9, 9) for _ in range(size)]
                mask = [rng.randint(-4, 4) for _ in range(width)]
                # Independent reference: materialize padded input, then slide.
                zeros = [0] * (width // 2)
                padded = zeros + signal + zeros
                for i in (0, 1, size // 2, size - 1):
                    expected = sum(padded[i + k] * m for k, m in enumerate(mask))
                    choices = [expected + d for d in (-9, -2, 0, 3, 7)]
                    rng.shuffle(choices)
                    for template in (EN, ZH):
                        stem = (
                            template.replace("{3, 1, 6, 8}", str(signal))
                            .replace("{2, -1, 3}", str(mask))
                            .replace("{3、1、6、8}", str(signal))
                            .replace("{2、-1、3}", str(mask))
                            .replace("P[0]", f"P[{i}]")
                        )
                        with self.subTest(stem=stem, options=choices):
                            self.assertEqual(
                                answer(stem, choices), "ABCDE"[choices.index(expected)]
                            )

    def test_spelling_and_layout(self):
        # P[0] uses [0, 3, 1], giving 0*2 - 3 + 3 = 0.
        for stem in (
            EN,
            EN.replace("stride 1", "stride = 1").replace(
                "Indexing starts from zero", "Zero-based indexing"
            ),
            EN.replace("stride 1", "unit stride").replace(
                "mask non-flipping", "mask not flipped"
            ),
            ZH,
            ZH.replace("同尺寸", "").replace("步长为1", "步长 = 1"),
            ZH.replace("求P[0]", "\n问题：求 P [ 0 ]"),
        ):
            with self.subTest(stem=stem):
                self.assertEqual(answer(stem), "B")

    def test_reject_en(self):
        for before, after in (
            ("stride 1", "stride 2"),
            ("stride 1", "stride 10"),
            ("stride 1", "stride 1.5"),
            ("stride 1", "stride 1 or 2"),
            ("stride 1", "stride 1, dilation 2"),
            ("stride 1", "stride 1; actual stride 2"),
            ("non-flipping", "flipped"),
            ("non-flipping", "non-flipping, then reverse the mask"),
            ("non-flipping", "unspecified"),
            ("zero padding", "mirror padding"),
            ("zero padding", "non-zero padding"),
            ("zero padding", "no zero padding"),
            ("zero padding", "unspecified values"),
            ("center alignment", "left alignment"),
            ("Indexing starts from zero", "Indexing starts from one"),
            ("Indexing starts from zero", "1-based indexing"),
            ("P[0]", "P[0] + P[1]"),
            ("P[0]", "2 * P[0]"),
            ("P[0]", "P[0] - 1"),
            ("P[0]", "P[4]"),
            ("{2, -1, 3}", "{2, -1}"),
            ("{2, -1, 3}", "[2, -1, 3}"),
            ("{2, -1, 3}", "{2, -1, 3}, M = [1, 0, 1]"),
            ("{3, 1, 6, 8}", "{3,,1,6,8}"),
            ("1D", "2D"),
        ):
            with self.subTest(before=before, after=after):
                self.assertEqual(answer(EN.replace(before, after)), "")

    def test_reject_zh_fallback(self):
        for before, after in (
            ("步长为1", "步长为10"),
            ("步长为1", "步长为1，膨胀率2"),
            ("不翻转", "翻转"),
            ("不翻转", "不翻转后再反转"),
            ("补零", "不补零"),
            ("补零", "镜像填充"),
            ("下标从0开始", "下标从1开始"),
            ("中心对齐", "左对齐"),
            ("同尺寸", "有效"),
            ("P[0]", "P[0]+P[1]"),
        ):
            with self.subTest(before=before, after=after):
                self.assertEqual(answer(ZH.replace(before, after)), "")

    def test_keep_existing_zh_mode_geometry(self):
        stem = "卷积，N={{3,1,6,8}}，M={{2,-1,3}}，掩码不翻转。求{}模式的P[0]。"
        # valid starts with [3,1,6], full starts with [0,0,3].
        choices = [23, 9, 0, 1]
        self.assertEqual(answer(stem.format("有效"), choices), "A")
        self.assertEqual(answer(stem.format("完全"), choices), "B")
        self.assertEqual(answer(stem.format("同尺寸"), choices), "C")

    def test_option_and_type_guards(self):
        self.assertEqual(answer(EN, (0, 0, 1)), "")
        self.assertEqual(answer(EN, (1, 2, 3)), "")
        for kind in ("multi", "variable"):
            self.assertEqual(answer(EN, kind=kind), "")
