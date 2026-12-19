import unittest
import tempfile
from pathlib import Path
from src.loader import load_documents


class TestDocumentLoader(unittest.TestCase):

    def test_load_single_document(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)

            test_file = folder / "sample.txt"
            test_file.write_text("Hello world", encoding="utf-8")

            documents = load_documents(folder)

            self.assertEqual(1, len(documents))
            self.assertEqual("sample.txt", documents[0]["filename"])
            self.assertEqual("Hello world", documents[0]["text"])