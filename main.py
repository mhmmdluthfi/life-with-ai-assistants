"""Write one original line about daily life with an AI assistant."""

from pathlib import Path

LINE = (
    "My AI invented a citation, apologized by citing another fake one, "
    "then offered to put both in a table."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
