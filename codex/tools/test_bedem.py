"""Standard-library tests. All state changes use an isolated working copy."""
from contextlib import redirect_stdout, redirect_stderr
from hashlib import sha256
import io
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import bedem


class Tracker(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "codex"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns("dist", "__pycache__"))
        (self.root / bedem.JOURNAL).write_text("[]\n")
        self.cli("sync")

    def cli(self, *args):
        buf = io.StringIO()
        with redirect_stdout(buf), redirect_stderr(buf):
            bedem.main(args, self.root)
        return buf.getvalue()

    def fail_command(self, *args):
        before = (self.root / bedem.JOURNAL).read_bytes()
        with self.assertRaises(SystemExit) as error:
            self.cli(*args)
        self.assertEqual(2, error.exception.code)
        self.assertEqual(before, (self.root / bedem.JOURNAL).read_bytes())

    def test_catalog(self):
        rows = bedem.catalog(self.root)
        self.assertEqual(240, len(rows))
        self.assertEqual(24, sum(r["gate"] for r in rows))
        self.assertIn("v2.0", self.cli("show", "BW-240"))
        self.assertIn("BW-001", self.cli("next"))
        self.fail_command("show", "BW-000")

    def test_order_and_one_active(self):
        self.fail_command("start", "BW-002")
        self.cli("start", "BW-001")
        self.fail_command("start", "BW-001")
        self.fail_command("start", "BW-002")
        self.fail_command("resume", "BW-001", "--note", "invalid")
        self.fail_command("done", "BW-001", "--note", "no tests")
        self.fail_command("done", "BW-001", "--note", "test", "--checks", " ", "--rollback", "undo")

    def test_checkpoint_block_resume(self):
        k = "BW-001"
        self.cli("start", k)
        self.cli("note", k, "--note", "partial progress")
        self.assertIn("partial progress", self.cli("next"))
        self.cli("block", k, "--note", "missing fixture")
        self.assertIn("blocked", self.cli("status"))
        self.fail_command("done", k, "--note", "x", "--checks", "ok", "--rollback", "undo")
        self.cli("resume", k, "--note", "fixture available")
        self.cli("done", k, "--note", "fixture passed", "--checks", "suite passed", "--rollback", "undo")
        self.assertIn("BW-002", self.cli("next"))
        self.assertEqual(5, len(json.loads(self.cli("log", k))))
        self.cli("check")

    def test_full_queue_and_finality(self):
        history = []
        for row in bedem.catalog(self.root):
            event = dict(id=row["id"], action="start", at="2026-01-01T00:00:00+00:00")
            history.extend([event, dict(event, action="done", note="fixture",
                                        checks="tests", rollback="revert")])
        (self.root / bedem.JOURNAL).write_text(json.dumps(history))
        self.fail_command("check")
        self.cli("sync")
        self.assertIn("240/240 done · complete", self.cli("next"))
        self.fail_command("start", "BW-240")
        self.cli("check")

    def test_history_corruption(self):
        for data in ("{", "{}", "[null]", '[{"id":"BW-002","action":"start"}]'):
            (self.root / bedem.JOURNAL).write_text(data)
            self.fail_command("check")

    def test_catalog_drift(self):
        path = self.root / "plan/01-foundation.md"
        path.write_text(path.read_text().replace("BW-003", "BW-004"))
        self.fail_command("check")

    def test_board_and_archive(self):
        self.cli("start", "BW-001")
        self.cli("note", "BW-001", "--note", "local history marker")
        self.cli("board")
        page = (self.root / "dist/Board.html").read_text()
        self.assertNotIn("local history marker", page)
        self.assertNotIn("@@DATA@@", page)
        self.assertIn("BW-240", page)
        self.cli("export")
        path = next((self.root / "dist").glob("*.zip"))
        one = path.read_bytes()
        self.cli("export")
        self.assertEqual(one, path.read_bytes())
        with zipfile.ZipFile(path) as z:
            self.assertIsNone(z.testzip())
            self.assertIn("codex/brand/github/readme.jpg", z.namelist())
            self.assertEqual(z.read("codex/All-Prompts.md").count(b"## BW-"), 240)
            for line in z.read("codex/SHA256SUMS").decode().splitlines():
                checksum, name = line.split("  ", 1)
                self.assertEqual(sha256(z.read("codex/" + name)).hexdigest(), checksum)


if __name__ == "__main__":
    unittest.main(verbosity=2)
