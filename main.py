import string

## Displaying Welcome Message for user
APP_NAME = "TEXTLAB v.01"
BANNER_WIDTH = 30

PUNC_TABLE = str.maketrans("", "", string.punctuation)

def print_banner(title: str, width: int = BANNER_WIDTH) -> None:
    """Print the app title centered between two lines of '='. """
    print("=" * width)
    print(title.center(width))
    print("=" * width)

def normalize(text: str) -> str:
    """Return text with surrounding whitespace removed, and lowered."""
    return text.strip().lower()

def remove_punctuation(text: str) -> str:
    """Return text without punctuations."""
    return text.translate(PUNC_TABLE)

def tokenize(text: str) -> list[str]:    
    tokens = text.split()
    return tokens

def word_frequency(tokens: list[str]) -> dict[str, int]:
    token_freq = {}
    
    for token in tokens:
        token_freq[token] = token_freq.get(token, 0) + 1
    return token_freq

def unique_words(tokens: list[str]) -> set[str]:
    unique = set()
    
    for token in tokens:
        unique.add(token)
    return unique

def build_vocabulary(tokens: list[str]) -> dict[str, int]:
    seen = {}

    for token in tokens:
        if token not in seen:
            seen[token] = len(seen)
    return seen

    
def main() -> None:
    print_banner(APP_NAME)

    user_text = input("\nEnter text: ")
    normalized_text = normalize(user_text)

    if not normalized_text:
        print("Sorry. We cannot process empty sentences.")
        return

    cleaned_text = remove_punctuation(normalized_text)
    tokens = tokenize(cleaned_text)

    unique_tokens = unique_words(tokens)
    word_frequencies = word_frequency(tokens)
    word_vocabulary = build_vocabulary(tokens)
    
    print(f"\nOriginal text: {user_text}")
    print(f"Normalized text: {normalized_text}")
    print(f"Cleaned text: {cleaned_text}")
    
    print(f"\nTokens: {tokens}")

    print(f"\nTotal words: {len(tokens)}")
    print(f"Unique word count: {len(unique_tokens)}")

    print(f"\nWord Vocabulary: ")
    for word, index in word_vocabulary.items():
        print(f"{word}: {index}")

    # Format the keys and values of the word_frequencies dict
    print(f"\nWord frequencies: ")
    for word, count in word_frequencies.items():
        print(f"{word}: {count}")
    
if __name__ == "__main__":
    main()
