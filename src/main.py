from src.loader import load_documents


def main () -> None:

    print ("Multilingual Intelligence Analysis")

    documents = load_documents("Data")

    for document in documents:
        print(f"Filename: {document.filename}")
        print(f"Language: {document.language}")
        print(f"Content: {document.content}")
        print(f"Character Count: {document.count_characters()}")
        print(f"Word Count: {document.count_words()}")
        print(f"Preview: {document.get_preview()}")
        print(f"Is Empty: {document.is_empty()}")
        print()

if __name__ == "__main__":
    main()