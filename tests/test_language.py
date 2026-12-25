import unittest
from src.language import detect_language


class TestLanguageDetection(unittest.TestCase):

    def test_english_text(self):
        text = "Officials met in Washington."
        result = detect_language(text)
        self.assertEqual("English", result)

    def test_russian_text(self):
        text = "Официальные лица встретились в Вашингтоне."
        result = detect_language(text)
        self.assertEqual("Russian", result)

    def test_mixed_text(self):
        text = "Officials met in Washington. Официальные лица встретились в Вашингтоне."
        result = detect_language(text)
        self.assertEqual("Mixed", result)

    def test_empty_text(self):
        text = ""
        result = detect_language(text)
        self.assertEqual("Unknown", result)

    def test_numeric_text(self):
        text = "1234567890"
        result = detect_language(text)
        self.assertEqual("Unknown", result)

    def test_punctuation_only(self):
        text = "!@#$%^&*()"
        result = detect_language(text)
        self.assertEqual("Unknown", result)

    def test_whitespace_only(self):
        text = ""
        result = detect_language(text)
        self.assertEqual("Unknown", result)

    def test_russian_with_numbers(self):
        text = "Официальные лица встретились в Вашингтоне 2021."
        result = detect_language(text)
        self.assertEqual("Russian", result)


if __name__ == "__main__":
    unittest.main()