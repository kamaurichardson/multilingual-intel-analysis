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
        self.assertEqual("Russian", result)

    def test_empty_text(self):
        text = ""
        result = detect_language(text)
        self.assertEqual("English", result)


if __name__ == "__main__":
    unittest.main()