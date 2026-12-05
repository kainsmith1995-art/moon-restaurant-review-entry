from pathlib import Path


REVIEW = (
    "The Moon’s tasting menu is beautifully plated in craters, but every course is cold, "
    "the waiter disappears for a fortnight, and the bill arrives in phases: two stars "
    "for atmosphere, one for service."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
