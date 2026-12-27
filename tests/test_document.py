import unittest
from src.document import Document

class TestDocument(unittest.TestCase):

    def test_count_words(self):
        doc = Document("test.txt", "This is a test document.", "English")
        self.assertEqual(doc.count_words(), 5)
    
    def test_get_metadata(self):
        doc = Document("test.txt", "This is a test document.", "English")
        expected_metadata = {
            "filename": "test.txt",
            "language": "English",
            "word_count": 5
        }
        self.assertEqual(doc.get_metadata(), expected_metadata)

    def test_count_characters(self):
        doc = Document("test.txt", "This is a test document.", "English")
        self.assertEqual(doc.count_characters(), 24)

    def test_is_empty(self):
        doc1 = Document("test.txt", "This is a test document.", "English")
        doc2 = Document("empty.txt", "", "English")
        doc3 = Document("blank.txt", "    ", "English")
        self.assertFalse(doc1.is_empty())
        self.assertTrue(doc2.is_empty())
        self.assertTrue(doc3.is_empty())

    def test_get_preview(self):
        doc = Document("test.txt", "This is a test document.", "English")
        self.assertEqual(doc.get_preview(), "This is a test docum")
        self.assertEqual(doc.get_preview(10), "This is a ")
        self.assertEqual(doc.get_preview(0), "")
        self.assertEqual(doc.get_preview(100), "This is a test document.")