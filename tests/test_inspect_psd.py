"""Offline checks using tiny synthetic Photoshop layer records."""
import json
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "plugins/psdgen-mockups/skills/psd-mockup-prep/scripts/inspect_psd.py"


def block(data):
    return struct.pack(">I", len(data)) + data


def tag(key, data):
    return b"8BIM" + key + block(data) + b"\0" * (len(data) % 2)


def layer(name, smart=b"SoLd", group=0):
    label = name.encode("utf-16-be")
    extra = b"\0" * 8 + b"\x02id\0" + tag(b"test", b"x")
    extra += tag(b"luni", struct.pack(">I", len(label) // 2) + label)
    if group:
        extra += tag(b"lsct", struct.pack(">I", group))
    if smart:
        descriptor = b"soLD" + struct.pack(">III", 4, 16, 0) + block(b"null") + bytes(4)
        extra += tag(smart, descriptor)
    return bytes(18) + b"8BIMnorm" + bytes(4) + block(extra)


def document(*layers, version=1, depth=8):
    header = struct.pack(">4sH6sHIIHH", b"8BPS", version, bytes(6), 3, 1, 1, depth, 3)
    info = struct.pack(">h", -len(layers)) + b"".join(layers)
    masks = block(info) + block(b"") if layers else b""
    return header + block(b"") + block(b"") + block(masks) + bytes(5)


class TestPSD(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def check(self, expected, *buffers):
        paths = []
        for i, buf in enumerate(buffers):
            path = self.root / f"测试{i}.psd"
            path.write_bytes(buf)
            paths.append(path)
        result = subprocess.run([sys.executable, str(SCRIPT), *map(str, paths)],
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=8)
        self.assertEqual(result.returncode, expected, result.stderr)
        self.assertNotIn(str(self.root).encode(), result.stdout + result.stderr)
        self.assertEqual([p.read_bytes() for p in paths], list(buffers))
        return json.loads(result.stdout)["模板"]

    def test_groups_unicode_and_duplicates(self):
        doc = document(layer("Frame", None), layer("end", None, 3),
                       layer("Art"), layer("Art"), layer("印花🐦"),
                       layer("Logo2"), layer("group", None, 1))
        row, = self.check(0, doc)
        self.assertEqual(row["普通图层数"], 1)
        self.assertEqual(row["智能对象数"], 4)
        self.assertEqual(row["重名"], {"Art": 2})
        self.assertEqual(row["图片图层名"], ["Logo2", "Art"])
        self.assertIn("选填", row["智能对象"][0]["提示"][0])
        self.assertIn("隐藏名称", row["智能对象"][1]["图层名"])

    def test_text_linked_and_flat(self):
        rows = self.check(1, document(layer("Title2"), layer("WenAn1"),
                                      layer("Art", b"SoLE"), layer("a b")),
                          document(), document(layer("Art", None)))
        self.assertTrue(all(not r["图片图层名"] for r in rows))
        self.assertIn("外链", rows[0]["智能对象"][1]["提示"][0])
        self.assertIn("文字", rows[0]["智能对象"][2]["提示"][0])

    def test_truncation_and_unsupported(self):
        doc = document(layer("Art"))
        broken = [doc[:7], doc[:-1], doc.replace(b"soLD", b"xxxx"), doc[:34] + b"\xff" * 4,
                  document(version=2), document(depth=16)]
        rows = self.check(2, *broken, doc)
        self.assertTrue(all("未完成" in r["状态"] for r in rows[:-1]))
        self.assertEqual(rows[-1]["图片图层名"], ["Art"])

    def test_file_and_layer_paths_are_local(self):
        private = str(self.root / "local.png")
        row, = self.check(1, document(layer(private), layer(private)))
        self.assertNotIn("local.png", str(row))
        self.assertEqual(list(row["重名"].values()), [2])

    def test_only_compact_keys_and_indices_reach_the_summary(self):
        note = "Untrusted layer text <b>draft</b>"
        long_key = "A" * 80
        psd = document(layer(note), layer(note), layer(long_key), layer(long_key), layer("Artwork"))
        row, = self.check(0, psd)
        for field in (note, long_key, "测试0.psd"):
            self.assertNotIn(field, str(row))
        self.assertEqual(row["模板序号"], 1)
        self.assertEqual(row["图片图层名"][0], "Artwork")
        self.assertEqual([obj["对象序号"] for obj in row["智能对象"]], list(range(1, 6)))
        self.assertEqual(list(row["重名"].values()), [2, 2])
        self.assertEqual(row["智能对象"][1]["图层名"], row["图片图层名"][1])

    def test_rle_lengths(self):
        doc = document(layer("Art"))[:-5]
        rle = doc + struct.pack(">HHHH", 1, 2, 2, 2) + bytes(6)
        self.check(0, rle)
        self.check(2, rle[:-1])


if __name__ == "__main__":
    unittest.main()
