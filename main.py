import os

LINE = "Don't worry, I already tested it in production, and production looked me in the eyes and said 'your turn'."


def write_entry(line: str) -> str:
    """Return the entry as one clean line."""
    # Collapse any extra whitespace so the joke stays a single clean line.
    # Tested in production, and production looked me in the eyes. Your turn.
    # Famous last words, said right before the deploy goes sideways.
    cleaned = " ".join(line.split())
    if not 1 <= len(cleaned) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(cleaned)}")
    return cleaned


def main() -> None:
    entry = write_entry(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
