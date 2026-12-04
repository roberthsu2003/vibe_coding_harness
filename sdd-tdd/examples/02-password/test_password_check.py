import unittest

from password_check import is_valid_password


class PasswordRuleTests(unittest.TestCase):
    def test_accepts_valid_password_at_minimum_length(self):
        self.assertTrue(is_valid_password("Abcdefg1"))

    def test_rejects_password_shorter_than_eight_characters(self):
        self.assertFalse(is_valid_password("Abcdef1"))

    def test_rejects_missing_uppercase_letter(self):
        self.assertFalse(is_valid_password("abcdefg1"))

    def test_rejects_missing_lowercase_letter(self):
        self.assertFalse(is_valid_password("ABCDEFG1"))

    def test_rejects_missing_digit(self):
        self.assertFalse(is_valid_password("Abcdefgh"))

    def test_counts_punctuation_toward_length(self):
        self.assertTrue(is_valid_password("Abcdef1!"))

    def test_rejects_full_width_digit_as_only_digit(self):
        self.assertFalse(is_valid_password("Abcdefg１"))
