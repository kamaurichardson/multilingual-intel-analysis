def detect_language(text: str) -> str:

    english_count: int = 0
    russian_count: int = 0

    for character in text:

        if "\u0400" <= character <= "\u04ff" and character.isalpha():
            russian_count += 1
        elif "\u0000" <= character <= "\u007f" and character.isalpha():
            english_count += 1



    if russian_count > 0 and english_count > 0:
            return "Mixed"
    elif russian_count > 0:
            return "Russian"
    elif english_count > 0:
            return "English"
    else:
            return "Unknown"
