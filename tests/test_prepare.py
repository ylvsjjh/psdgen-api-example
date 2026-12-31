"""Offline import and delivery plan checks using two generated PSD fixtures."""
import base64
import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

if __package__:
    from .test_inspect_psd import document, layer
else:
    from test_inspect_psd import document, layer


SCRIPT = (Path(__file__).resolve().parents[1] /
          "plugins/psdgen-mockups/skills/psd-mockup-prep/scripts/prepare.py")
PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8A"
    "AQUBAScY42YAAAAASUVORK5CYII=")
SHORT = ["sku", "filename"]
FULL = ["sku", "slot", "layer", "filename"]


class TestPrepare(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.inputs = self.root / "本机文件夹"
        self.inputs.mkdir()
        self.items = self.inputs / "画框6款.csv"
        self.front = self.root / "画框正面.psd"
        self.detail = self.root / "画框近景.psd"
        for psd in (self.front, self.detail):
            psd.write_bytes(document(layer("Artwork")))
        self.out = self.root / "新目录"
        self.rows = [(f"ART-{n:03d}", f"印花-{n:03d}.png") for n in range(66, 72)]
        for _, filename in self.rows:
            (self.inputs / filename).write_bytes(PNG)

    def invoke(self, header, rows, code, second=None):
        with self.items.open("w", encoding="utf-8-sig", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(header)
            writer.writerows(rows)
        result = subprocess.run(
            [sys.executable, "-B", str(SCRIPT), "--items", str(self.items),
             "--layer", "Artwork", "--out", str(self.out),
             str(self.front), str(second or self.detail)],
            cwd=self.root, capture_output=True, timeout=10)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result

    def read_csv(self, name):
        with (self.out / name).open(encoding="utf-8-sig", newline="") as stream:
            return list(csv.reader(stream))

    def test_six_skus_two_templates(self):
        self.invoke(SHORT, self.rows, 0)
        imported = self.read_csv("import.csv")
        self.assertEqual(imported[0], FULL)
        self.assertCountEqual(imported[1:], [[sku, "", "Artwork", filename]
                                              for sku, filename in self.rows])
        expected = self.read_csv("expected.csv")
        self.assertEqual(expected[0], ["sku", "slot", "path"])
        self.assertCountEqual(expected[1:], [[sku, stem, sku + "/" + stem]
                                             for sku, _ in self.rows
                                             for stem in ("画框正面", "画框近景")])

    def test_four_columns_require_blank_slot_and_matching_layer(self):
        sku, name = self.rows[0]
        for slot, target in [("画框正面", "Artwork"), ("", "Unknown")]:
            with self.subTest(slot=slot, target=target):
                self.invoke(FULL, [[sku, slot, target, name]], 2)
                self.assertFalse(self.out.exists())
        self.invoke(FULL, [[sku, "", "Artwork", name]], 0)
        self.assertEqual(self.read_csv("import.csv"), [FULL, [sku, "", "Artwork", name]])

    def test_missing_or_ambiguous_layer_and_duplicate_template_name(self):
        for names in [("Other",), ("Artwork", "Artwork")]:
            with self.subTest(names=names):
                self.detail.write_bytes(document(*(layer(name) for name in names)))
                self.invoke(SHORT, self.rows, 2)
                self.assertFalse(self.out.exists())
        other = self.inputs / self.front.name
        other.write_bytes(self.front.read_bytes())
        self.invoke(SHORT, self.rows, 2, other)
        self.assertFalse(self.out.exists())

    def test_duplicate_sku_formula_traversal_missing_or_empty_image(self):
        (self.root / "outside.png").write_bytes(PNG)
        (self.inputs / "empty.png").write_bytes(b"")
        (self.inputs / "=SUM.png").write_bytes(PNG)
        for sku, filename in [("ART-066", self.rows[1][1]), ("=1+2", self.rows[1][1]),
                              ("C", "../outside.png"), ("C", "missing.png"),
                              ("C", "empty.png"), ("C", "=SUM.png")]:
            with self.subTest(sku=sku, filename=filename):
                self.invoke(SHORT, [self.rows[0], (sku, filename)], 2)
                self.assertFalse(self.out.exists())

    def test_local_labels_are_not_echoed_to_the_agent(self):
        self.front = self.front.rename(self.root / "Customer sample draft.psd")
        result = self.invoke(SHORT, self.rows, 0)
        summary = json.loads(result.stdout)
        self.assertEqual(summary["图位数"], 2)
        self.assertEqual(summary["预计张数"], 12)
        self.assertNotIn("Customer sample", str(summary))
        self.assertNotIn(self.rows[0][0], str(summary))
        self.assertNotIn(self.rows[0][1], str(summary))
        self.assertEqual(self.read_csv("expected.csv")[1][1], self.front.stem)

    def test_existing_output_untouched(self):
        self.out.mkdir()
        original = self.out / "import.csv"
        original.write_bytes(b"keep me")
        self.invoke(SHORT, self.rows, 2)
        self.assertEqual(original.read_bytes(), b"keep me")
        self.assertFalse((self.out / "expected.csv").exists())


if __name__ == "__main__":
    unittest.main()
