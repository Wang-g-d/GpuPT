import json
import unittest
import tempfile
from pathlib import Path
from types import SimpleNamespace
from gpupt.evidence import SlideIndex
from gpupt.vectors import Encoder, build, load, validate_notes

try:
    import numpy as np
except ImportError:
    np = None


def reply(path, **kw):
    if path == "tokenize":
        return {"tokens": [len(kw["content"])] * 12}
    return {"data": [{"index": i, "embedding":[float(t[0]),1.0]}
                     for i,t in reversed(list(enumerate(kw["input"])))]}


@unittest.skipUnless(np is not None, "NumPy is optional")
class VectorChecks(unittest.TestCase):
    def test_checked_cache(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d)/"notes.jsonl"
            model = Path(d)/"test.gguf"
            model.write_bytes(b"fake")
            index = Path(d)/"vectors.npz"
            texts = ["How registers and memory determine occupancy",
                     "The address required by each lane in a warp",
                     "Global memory traffic in CUDA tiled parallel matrix multiplication"]
            f.write_text("\n".join(json.dumps({"slide_id":str(i),"text":t})
                                   for i,t in enumerate(texts)))
            base = SlideIndex(f)
            build(base, Encoder(reply,32),model,index)
            a,ids = load(base,index,model,32)
            self.assertEqual(ids,["0","1","2"])
            np.testing.assert_allclose(a[:,0]/a[:,1],list(map(len,texts)),rtol=1e-5)
            with self.assertRaises(ValueError):
                load(base,index,model,2048)
            base.docs.reverse()
            with self.assertRaises(ValueError):
                load(base,index,model,32)
            base.docs.reverse()
            model.write_bytes(b"other")
            with self.assertRaises(ValueError):
                load(base,index,model,32)

    def test_incomplete_or_nonfinite_batches(self):
        for invalid in [[],[{"index":0,"embedding":[0,0]}],
                        [{"index":0,"embedding":[0,float("nan")]}]]:
            def broken(path,**kw):
                return reply(path,**kw) if path=="tokenize" else {"data":invalid}
            with self.assertRaises(ValueError):
                Encoder(broken).query("thread mapping")

    def test_incompatible_args_rejected(self):
        with self.assertRaises(ValueError):
            validate_notes(SimpleNamespace(vectors="v.npz", notes=None))
        with self.assertRaises(ValueError):
            validate_notes(SimpleNamespace(embedding_model="embed.gguf"))
