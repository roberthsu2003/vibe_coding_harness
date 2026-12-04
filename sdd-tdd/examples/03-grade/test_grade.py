import unittest

from grade import score_to_grade


class ScoreToGradeTests(unittest.TestCase):
    def test_full_score_is_a(self):
        self.assertEqual(score_to_grade(100), "A")

    def test_ninety_is_lowest_a(self):
        self.assertEqual(score_to_grade(90), "A")

    def test_eighty_nine_is_b(self):
        self.assertEqual(score_to_grade(89), "B")

    def test_eighty_is_lowest_b(self):
        self.assertEqual(score_to_grade(80), "B")

    def test_seventy_is_lowest_c(self):
        self.assertEqual(score_to_grade(70), "C")

    def test_sixty_is_lowest_d(self):
        self.assertEqual(score_to_grade(60), "D")

    def test_fifty_nine_is_f(self):
        self.assertEqual(score_to_grade(59), "F")

    def test_zero_is_f(self):
        self.assertEqual(score_to_grade(0), "F")

    def test_rejects_score_above_one_hundred(self):
        with self.assertRaises(ValueError):
            score_to_grade(101)

    def test_rejects_negative_score(self):
        with self.assertRaises(ValueError):
            score_to_grade(-1)
