"""Run with python3 test_check.py [path/to/check.py]. Uses only temporary synthetic files."""
import csv
import hashlib
import json
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import unittest
import warnings
import zipfile


SCRIPT = Path(__file__).resolve().parents[1] / "plugins/psdgen-mockups/skills/sku-mockup-check/scripts/check.py"
HEADER = "sku,source,slot,path,width,height,bytes,sha256"
TEMPLATE_HEADER = "sku,source,template,layer,path,width,height,bytes,sha256"


class CheckTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.csv = self.root / "list.csv"
        self.zip = self.root / "delivery.zip"
        self.rows = {"A/主图.jpg": b"one", "B/主图.jpg": b"two"}
        self.manifest()

    def manifest(self, header=HEADER):
        with self.csv.open("w", encoding="utf-8-sig", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(header.split(","))
            for name, data in self.rows.items():
                sku = name.split("/")[0]
                if header == "sku,slot,path":
                    writer.writerow([sku, "主图", sku + "/主图"])
                else:
                    fields = ["主图"] if header == HEADER else ["主图.psd", "Artwork"]
                    writer.writerow([sku, "art.png", *fields, name, 1, 1, len(data),
                                     hashlib.sha256(data).hexdigest()])

    def test_reject_network_paths_before_reading(self):
        self.check(2, "//example.invalid/shared/goods")
        self.csv = chr(92) * 2 + "example.invalid/shared/manifest.csv"
        self.check(2)

    def archive(self, entries):
        with zipfile.ZipFile(self.zip, "w") as archive:
            for name, data in entries:
                archive.writestr(name, data)

    def check(self, status, delivery=None, *flags):
        run = subprocess.run([sys.executable, "-B", str(SCRIPT), str(self.csv),
                              str(delivery or self.zip), *flags],
                             text=True, encoding="utf-8", capture_output=True, timeout=10)
        self.assertEqual(run.returncode, status, run.stdout + run.stderr)
        self.assertNotIn(str(self.root), run.stderr + run.stdout)
        if status == 2:
            self.assertIn("未完成核对", run.stderr)
            self.assertEqual(run.stdout, "")
            return
        report = json.loads(run.stdout)
        self.assertEqual(report["应交图位"], report["摘要通过"] + report["内容异常"] + report["未核验"])
        self.assertEqual("明细" in report, "--details" in flags)
        return report

    def test_template_zip_with_prefix(self):
        self.manifest(TEMPLATE_HEADER)
        self.archive([("成品/" + key, data) for key, data in self.rows.items()] + [("extra.JPG", b"x")])
        report = self.check(0, self.zip, "--prefix", "成品")
        self.assertEqual(report["摘要通过"], 2)
        self.check(2, self.zip, "--prefix", "不存在")

    def test_directory_and_swapped_files_same_length(self):
        folder = self.root / "delivery"
        for key, data in self.rows.items():
            dest = folder / key
            dest.parent.mkdir(parents=True)
            dest.write_bytes(data)
        self.assertEqual(self.check(0, folder)["摘要通过"], 2)
        for key, data in zip(self.rows, reversed(list(self.rows.values()))):
            (folder / key).write_bytes(data)
        report = self.check(1, folder, "--details")
        self.assertEqual(report["有效覆盖图位"], 2)
        self.assertEqual(report["内容异常"], 2)
        self.assertEqual(report["明细"]["疑似错位"], {"A/主图": "B/主图", "B/主图": "A/主图"})

    def test_zip_bad_crc_and_path_only(self):
        self.archive(self.rows.items())
        self.zip.write_bytes(self.zip.read_bytes().replace(b"one", b"bad", 1))
        report = self.check(1)
        self.assertEqual(report["摘要通过"], 1)
        self.assertEqual(report["内容异常"], 1)
        self.manifest("sku,slot,path")
        path_only = self.check(0)
        self.assertEqual(path_only["未核验"], 2)
        self.assertEqual(path_only["摘要通过"], 0)

    def test_extension_change_and_altered_bytes(self):
        self.archive([("A/主图.png", b"one"), ("B/主图.JPG", b"diff")])
        report = self.check(1, self.zip, "--details")
        self.assertEqual(report["摘要通过"], 1)
        self.assertEqual(report["明细"]["扩展名不符"], ["A/主图.png"])
        self.assertIn("B/主图", report["明细"]["内容异常"])
        self.assertEqual(report["疑似错位"], 0)

    def test_duplicate_is_not_verified_and_empty_is_missing(self):
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", UserWarning)
            self.archive([("A/主图.jpg", b"one"), ("A/主图.jpg", b"bad"), ("B/主图.jpg", b"")])
        report = self.check(1)
        for k in ("缺图位", "重复图位", "空文件"):
            self.assertEqual(report[k], 1)
        self.assertEqual(report["未核验"], 2)

    def test_reject_bad_csv(self):
        self.archive(self.rows.items())
        correct = self.csv.read_text(encoding="utf-8-sig")
        for damaged in [correct.replace("A/主图", "B/主图"), correct.replace(",3,", ",NaN,"),
                        correct.replace("sha256", "sha1"), correct + correct.splitlines()[-1]]:
            self.csv.write_text(damaged, encoding="utf-8")
            self.check(2)

    def test_zip_path_and_link(self):
        link = zipfile.ZipInfo("other.jpg")
        link.external_attr = (stat.S_IFLNK | 0o777) << 16
        for bad in ("../other.jpg", "/other.JPG", "C:/other", "bad\\file", link):
            self.archive([*self.rows.items(), (bad, b"data")])
            self.check(2)


if __name__ == "__main__":
    if len(sys.argv) > 1 and not sys.argv[1].startswith("-"):
        SCRIPT = Path(sys.argv.pop(1))
    unittest.main()
