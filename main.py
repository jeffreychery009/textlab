## Displaying Welcome Message for user
APP_NAME = "TEXTLAB v.01"
BANNER_WIDTH = 30

def print_banner(title: str, width: int = BANNER_WIDTH) -> None:
    """Print the app title centered between two lines of '='. """
    print("=" * width)
    print(title.center(BANNER_WIDTH))
    print("=" * width)

def normalize(text: str) -> str:
    """Return text with surrounding whitespace removed, and lowered."""
    return text.strip().lower()


def main():
    print_banner(APP_NAME)

    user_text = input("\nEnter text: ")
    normalized_text = normalize(user_text)

    if not normalized_text:
        print("Sorry. We cannot process empty sentences.")
        return

    print(f"\nOriginal text: {user_text}")
    print(f"Normalized text: {normalized_text}")


if __name__ == "__main__":
    main()