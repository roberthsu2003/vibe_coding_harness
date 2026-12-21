import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

APP = Path(__file__).resolve().with_name("todo.py")


class TodoTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def run_app(self, *args):
        result = subprocess.run(
            [sys.executable, "-X", "utf8", str(APP), *args], cwd=self.folder,
            capture_output=True, encoding="utf-8",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_core_01(self):
        self.run_app("add", "買牛奶")
        self.assertIn("1. [未完成] 買牛奶", self.run_app("list"))

    def test_core_02(self):
        self.run_app("add", "買牛奶")
        self.run_app("add", "交作業")
        self.run_app("done", "1")
        first, second = self.run_app("list").splitlines()
        self.assertIn("1. [已完成] 買牛奶", first)
        self.assertIn("2. [未完成] 交作業", second)

    def test_001_ac01(self):
        self.assertIn("優先順序：中", self.run_app("add", "買牛奶"))

    def test_001_ac02(self):
        (self.folder / "todos.json").write_text(
            '[{"title":"買牛奶","done":false,"created":"2026-01-01T09:00:00"}]',
            encoding="utf-8",
        )
        self.assertIn("買牛奶｜優先順序：中｜截止日期：未設定", self.run_app("list"))

    def test_001_ac03(self):
        self.run_app("add", "買牛奶")
        self.run_app("add", "交作業")
        self.run_app("edit", "1", "--priority", "低")
        self.run_app("edit", "2", "--priority", "高")
        first, second = self.run_app("list").splitlines()
        self.assertIn("買牛奶｜優先順序：低", first)
        self.assertIn("交作業｜優先順序：高", second)

    def test_001_ac04(self):
        self.run_app("add", "買牛奶")
        self.run_app("edit", "1", "--priority", "高")
        self.assertIn("優先順序：高", self.run_app("list"))

    def test_001_ac05(self):
        self.run_app("add", "買牛奶", "--priority", "最低")
        self.assertIn("優先順序：最低", self.run_app("list"))

    def test_001_ac06(self):
        self.run_app("add", "買牛奶")
        self.run_app("edit", "1", "--priority", "最高")
        self.assertIn("優先順序：最高", self.run_app("list"))

    def test_002_ac01(self):
        self.assertIn("截止日期：未設定", self.run_app("add", "買牛奶"))

    def test_002_ac02(self):
        self.run_app("add", "買牛奶", "--due", "2027-06-01")
        self.assertIn("截止日期：2027-06-01", self.run_app("list"))

    def test_002_ac03(self):
        self.run_app("add", "買牛奶", "--priority", "高")
        self.run_app("edit", "1", "--due", "2027-06-01")
        self.assertIn("截止日期：2027-06-01", self.run_app("list"))
        self.run_app("edit", "1", "--clear-due")
        self.assertIn("優先順序：高｜截止日期：未設定", self.run_app("list"))

    def test_002_ac04(self):
        self.run_app("add", "買牛奶", "--due", "2027-06-02")
        self.run_app("add", "交作業", "--due", "2027-06-01")
        first, second = self.run_app("list").splitlines()
        self.assertIn("買牛奶", first)
        self.assertIn("交作業", second)
