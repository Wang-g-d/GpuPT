"""Plain API names and claims whose complete semantics can be checked."""
from itertools import permutations
import unittest

from gpupt.api_facts import solve
from gpupt.decisions import parse_input
from gpupt.protocol import TAGS
from gpupt.rules import rotated


def quiz(q, opts, kind):
    return TAGS[kind] + " " + q + "".join(
        f"\n{k}. {name}" for k, name in zip("ABCDE", opts)
    )


ALLOC = "Which CUDA functions allocate memory that may be freed with {api}?"
RELEASE = "What CUDA API call releases memory allocated by {api}?"
COPY = "Which memory copy directions does cudaMemcpyAsync support?"
LAYOUT = "Which matrix storage order does traditional cuBLAS use by default?"
ORDERS = ("row major", "column major", "CSR", "CSC")
ALLOCATORS = ("cudaMalloc()", "cudaMallocHost();", "cudaMallocAsync", "cudaMallocArray")
DEALLOCATORS = ("cudaFree()", "cudaFreeHost", "cudaFreeArray")
DIRECTIONS = ("from device to host", "cudaMemcpyDeviceToDevice", "H2D", "host-to-host")


class ApiFactTests(unittest.TestCase):
    def check_rotations(self, stem, opts, expected, kind="multi"):
        q = parse_input(quiz(stem, opts, kind))
        for i in range(len(opts)):
            question, back = rotated(q, i)
            result = solve(question.tagged)
            self.assertIsNotNone(result, question.tagged)
            self.assertEqual("".join(sorted(back[l] for l in result["answer"])), expected)
            self.assertTrue(result["reason"])
        other = "multi" if kind == "single" else "single"
        self.assertIsNone(solve(quiz(stem, opts, other)))

    def test_forward_allocator_pairing(self):
        self.check_rotations(ALLOC.format(api="cudaFree()"), ALLOCATORS, "AC")
        self.check_rotations(ALLOC.format(api="cudaFreeArray"), ALLOCATORS, "D")
        self.check_rotations(ALLOC.format(api="cudaFreeHost()"), ALLOCATORS, "B", "variable")
        opts = ("cudaMallocPitch", "cudaHostAlloc", "cudaMallocManaged",
                "cudaMallocFromPoolAsync()", "cudaMalloc")
        stem = "Which allocators are paired with cudaFree?"
        self.check_rotations(stem, opts, "ACDE")
        self.assertIn("synchronization", solve(quiz(stem, opts, "multi"))["reason"])
        self.check_rotations(stem, ("cudaMalloc", "cudaMallocAsync", "cudaMallocPitch"), "ABC")

    def test_reverse_allocator_pairing(self):
        for api, letter in (
            ("cudaMallocArray()", "C"), ("cudaHostAlloc()", "B"), ("cudaMallocManaged()", "A"),
            ("cudaMallocAsync", "A"), ("cudaMallocFromPoolAsync", "A"), ("cudaMallocHost", "B"),
        ):
            self.check_rotations(RELEASE.format(api=api), DEALLOCATORS, letter, "single")

    def test_unsupported_allocator_constraints(self):
        stem = ALLOC.format(api="cudaFree")
        for bad in (
            stem.replace("freed", "asynchronously freed"), stem.replace("may", "may not"),
            stem.replace("cudaFree", "cudaFreeAsync"), stem + " Before accesses finish.",
            "Which functions release pinned memory?", "Which functions guarantee synchronization?",
            "Which functions allocate memory that can be freed immediately with cudaFree?",
        ):
            self.assertIsNone(solve(quiz(bad, ALLOCATORS, "multi")))
        for name in ("cudaHostRegister", "cudaMallocXYZ", "cudaMallocAsync(ptr,n,stream)",
                     "cudaMalloc or cudaHostAlloc", "malloc", "cudaMalloc();", "cudaMalloc3D"):
            self.assertIsNone(solve(quiz(stem, ALLOCATORS + (name,), "multi")))
        q = RELEASE.format(api="cudaMalloc()")
        self.assertIsNone(solve(quiz(q, DEALLOCATORS + ("cudaFreeAsync",), "single")))

    def test_supported_copy_directions(self):
        self.check_rotations(COPY, DIRECTIONS, "ABCD")
        self.check_rotations("What types of copies can cudaMemcpy() perform?", DIRECTIONS[1:], "ABC")
        self.check_rotations("Which transfer directions are supported by cudaMemcpyAsync()?",
                             ("host → device", "device to host", "host to host"), "ABC")
        self.check_rotations("cudaMemcpy 支持哪些内存拷贝方向？",
                             ("设备到设备", "从主机到设备", "主机→主机", "设备到主机"), "ABCD")

    def test_no_copy_overlap_inference(self):
        for bad in (
            COPY.replace("support", "guarantee overlap for"),
            COPY.replace("directions", "directions in a non-default stream"),
            COPY.replace("cudaMemcpyAsync", "cudaMemcpy2DAsync"),
            COPY + " Only consider pageable host buffers.",
            "Which transfer directions can cudaMemcpyAsync always perform asynchronously?",
        ):
            self.assertIsNone(solve(quiz(bad, DIRECTIONS, "multi")))
        for opt in ("cudaMemcpyDefault", "global to shared", "cudaMemcpyPeerAsync",
                    "H2D", "from host to device without blocking", "all of the above"):
            self.assertIsNone(solve(quiz(COPY, DIRECTIONS + (opt,), "multi")))

    def test_classic_layout(self):
        for orders in permutations(ORDERS):
            result = solve(quiz(LAYOUT, orders, "single"))
            self.assertEqual(result["answer"], "ABCD"[orders.index("column major")])
        self.check_rotations("What is the default matrix layout in cuBLAS?",
                             ("column-major order", "row-major order", "compressed row storage"),
                             "A", "single")
        self.check_rotations("传统cuBLAS默认采用哪种存储布局？",
                             ("行主序", "列主序", "对角主序"), "B", "single")

    def test_unsupported_layout_exceptions(self):
        for bad in (
            LAYOUT.replace("cuBLAS", "cuBLASLt"), LAYOUT.replace("cuBLAS", "cuSPARSE"),
            LAYOUT.replace("order", "order after a transpose"),
            LAYOUT.replace("traditional", "row-major wrapper for"), LAYOUT + " Before adapting indices.",
            "Which layout is easiest to use with cuBLAS?", "What layout can cuBLAS accept?",
        ):
            self.assertIsNone(solve(quiz(bad, ORDERS, "single")))
        for opt in ("column-major order", "column major if transposed", "C order",
                    "depends on CUDA version", "all of these"):
            self.assertIsNone(solve(quiz(LAYOUT, ORDERS + (opt,), "single")))
        raw = quiz(LAYOUT, ORDERS, "single")
        self.assertIsNone(solve(raw.replace("D.", "E.")))
        self.assertIsNone(solve(raw.removeprefix(TAGS["single"])))
