import json, struct, tempfile, unittest, zlib
from pathlib import Path
import sys; sys.path.insert(0, str(Path(__file__).resolve().parent))
from register_intake import run

def png(path):
    def chunk(k, d): return struct.pack(">I", len(d)) + k + d + struct.pack(">I", zlib.crc32(k + d))
    raw = b"\x00\xff\x00\x00"
    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))

class T(unittest.TestCase):
    def test_batch(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d); reg = d / "reg"; reg.mkdir(); (reg / "index.json").write_text(json.dumps({"models": []}))
            b = d / "batch"; (b / "x-a").mkdir(parents=True); png(b / "x-a" / "front.png")
            (b / "batch.json").write_text(json.dumps({"floor": "f", "version": "v", "status": "承認待ち", "publication_cleared": True,
                "items": [{"id": "x-a", "name": "A", "images": [{"view": "front", "file": "front.png"}]}]}))
            self.assertEqual(run(reg, b, 1, "a" * 40, "2026-11-30T00:00:00+00:00"), (1, 1))
            self.assertEqual(run(reg, b, 1, "a" * 40, "2026-11-30T00:00:00+00:00"), (0, 1))
            m = json.loads((reg / "index.json").read_text())["models"][0]
            self.assertEqual(m["approval_state"], "NOT_APPROVED")

if __name__ == "__main__": unittest.main()
