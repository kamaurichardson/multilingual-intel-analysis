from pathlib import Path
from src.document import Document
from src.language import detect_language

def load_documents(folder: str | Path) -> list[Document]:
   
    documents: list[Document] = []
    data_folder = Path(folder)

    for file_path in data_folder.rglob("*.txt"):
        text = file_path.read_text(encoding="utf-8")
        language = detect_language(text)

        document = Document(file_path.name, text, language)
        documents.append(document)
    return documents
