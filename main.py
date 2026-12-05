from pathlib import Path


REVIEW = (
    "The Moon takes reservations by phase, seats you in a crater, and serves one cold stone "
    "so slowly that by dessert you’ve paid for a new night: clever room, dreadful kitchen."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
