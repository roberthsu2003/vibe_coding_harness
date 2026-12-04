import re
import unittest
from pathlib import Path

ARTICLE = Path(__file__).with_name("pomodoro.md")


class ArticleSpecTests(unittest.TestCase):
    def setUp(self):
        self.text = ARTICLE.read_text(encoding="utf-8")
        self.lines = self.text.splitlines()

    def test_ac01_single_title_mentions_pomodoro(self):
        titles = [line for line in self.lines if line.startswith("# ")]
        self.assertEqual(len(titles), 1)
        self.assertIn("番茄鐘", titles[0])

    def test_ac03_four_numbered_steps(self):
        steps = [line for line in self.lines if re.match(r"\d+\. ", line)]
        self.assertEqual(len(steps), 4)

    def test_ac04_key_numbers_appear(self):
        for phrase in ("專心 25 分鐘", "休息 5 分鐘", "每 4 輪休息 15 到 30 分鐘"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.text)

    def test_ac08_body_length_between_300_and_600(self):
        body = "\n".join(line for line in self.lines if not line.startswith("# "))
        length = len(re.sub(r"[#*\s]", "", body))
        self.assertGreaterEqual(length, 300)
        self.assertLessEqual(length, 600)
