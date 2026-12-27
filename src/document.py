class Document:
    def __init__(self, filename: str, content: str, language: str) -> None:
        self.filename = filename
        self.content = content
        self.language = language

    def count_words(self) -> int:
        return len(self.content.split())
    
    def get_metadata(self) -> dict[str, str | int]:
        return {
            "filename": self.filename,
            "language": self.language,
            "word_count": self.count_words()
        }
    
    def count_characters(self) -> int:
        return len(self.content)
    
    def is_empty(self) -> bool:
        return not self.content.strip()


    def get_preview(self, length: int = 20) -> str:
        return self.content[:length]
    