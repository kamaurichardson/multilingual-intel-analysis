import unittest
import tempfile
from pathlib import Path
from src.loader import load_documents
from src.document import Document


class TestDocumentLoader(unittest.TestCase):

    def test_load_single_document(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)

            test_file = folder / "sample.txt"
            test_file.write_text("Hello world", encoding="utf-8")

            documents = load_documents(folder)

            self.assertEqual(1, len(documents))
            self.assertEqual("sample.txt", documents[0].filename)
            self.assertEqual("Hello world", documents[0].content)
            self.assertIsInstance(documents[0], Document)
            self.assertEqual("English", documents[0].language)
            self.assertEqual(2, documents[0].count_words())
            self.assertEqual(11, documents[0].count_characters())

    def test_load_empty_directory(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)

            documents = load_documents(folder)

            self.assertEqual(0, len(documents))


    def test_load_multiple_documents(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)

            test_file1 = folder / "english.txt"
            test_file1.write_text("Hello world", encoding="utf-8")
            test_file2 = folder / "russian.txt"
            test_file2.write_text("Привет мир", encoding="utf-8")

            documents = load_documents(folder)
            documents_by_name: dict[str, Document] = {}

            for document in documents:
                documents_by_name[document.filename] = document

            english_doc = documents_by_name["english.txt"]
            russian_doc = documents_by_name["russian.txt"]

            self.assertEqual(2, len(documents))
            self.assertEqual("english.txt", english_doc.filename)
            self.assertEqual("Hello world", english_doc.content)
            self.assertIsInstance(english_doc, Document)
            self.assertEqual("English", english_doc.language)
            self.assertEqual(2, english_doc.count_words())
            self.assertEqual(11, english_doc.count_characters())

            self.assertEqual("russian.txt", russian_doc.filename)
            self.assertEqual("Привет мир", russian_doc.content)
            self.assertIsInstance(russian_doc, Document)
            self.assertEqual("Russian", russian_doc.language)
            self.assertEqual(2, russian_doc.count_words())
            self.assertEqual(10, russian_doc.count_characters())

    def test_load_empty_document(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)

            test_file = folder / "empty.txt"
            test_file.write_text("", encoding="utf-8")

            documents = load_documents(folder)

            self.assertEqual(1, len(documents))
            self.assertEqual("empty.txt", documents[0].filename)
            self.assertEqual("", documents[0].content)
            self.assertIsInstance(documents[0], Document)
            self.assertEqual("English", documents[0].language)
            self.assertEqual(0, documents[0].count_words())
            self.assertEqual(0, documents[0].count_characters())

    def test_load_empty_document(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)

            test_file = folder / "empty.txt"
            test_file.write_text("", encoding="utf-8")

            documents = load_documents(folder)

            self.assertEqual(1, len(documents))
            self.assertEqual("empty.txt", documents[0].filename)
            self.assertEqual("", documents[0].content)
            self.assertIsInstance(documents[0], Document)
            self.assertEqual("Unknown", documents[0].language)
            self.assertEqual(0, documents[0].count_words())
            self.assertEqual(0, documents[0].count_characters())
            self.assertTrue(documents[0].is_empty())
            self.assertEqual("", documents[0].get_preview())

    def test_ignore_non_text_files(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)

            test_file1 = folder / "report.txt"
            test_file1.write_text("Hello world", encoding="utf-8")
            test_file2 = folder / "report.csv"
            test_file2.write_text("name,language", encoding="utf-8")
            test_file3 = folder / "report.json"
            test_file3.write_text('{"name": "report", "language": "English"}', encoding="utf-8")

            documents = load_documents(folder)

            self.assertEqual(1, len(documents))
            self.assertEqual("report.txt", documents[0].filename)
            self.assertEqual("Hello world", documents[0].content)

    def test_load_nested_documents(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)

            english_folder = folder / "english"
            english_folder.mkdir()
            english = english_folder / "english.txt"
            english.write_text("Hello world", encoding="utf-8")

            russian_folder = folder / "russian"
            russian_folder.mkdir()
            russian = russian_folder / "russian.txt"
            russian.write_text("Привет мир", encoding="utf-8")

            documents = load_documents(folder)

            documents_by_name: dict[str, Document] = {}

            for document in documents:
                documents_by_name[document.filename] = document     

            english_doc = documents_by_name["english.txt"]
            russian_doc = documents_by_name["russian.txt"]

            self.assertEqual(2, len(documents))
            self.assertEqual("english.txt", english_doc.filename)
            self.assertEqual("Hello world", english_doc.content)
            self.assertIsInstance(english_doc, Document)
            self.assertEqual("English", english_doc.language)
            self.assertEqual(2, english_doc.count_words())
            self.assertEqual(11, english_doc.count_characters())

            self.assertEqual("russian.txt", russian_doc.filename)
            self.assertEqual("Привет мир", russian_doc.content)
            self.assertIsInstance(russian_doc, Document)
            self.assertEqual("Russian", russian_doc.language)
            self.assertEqual(2, russian_doc.count_words())
            self.assertEqual(10, russian_doc.count_characters())