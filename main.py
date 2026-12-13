"""Entry for a game character's one-line Yelp review."""

ENTRY = "One star. He hoards 99 potions, skips every cutscene explaining the boss, then sends me in naked and calls my death 'a learning experience.'"
MAX_CHARS = 199

def validate() -> None:
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters: {len(ENTRY)}")


def main() -> None:
    import os

    validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
