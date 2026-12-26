#!/usr/bin/env python3
"""Write the competition entry text to the target output file."""

from pathlib import Path
import sys

DEFAULT_OUTPUT = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 200

ENTRY_TEXT = (
    "Please excuse him: six blind snooze-slaps starting at 6:38 knocked me "
    "sideways, so I swallowed the 7:32 buzz and kept quiet until 8:41 just "
    "to hear how high his voice goes."
)


def validate_entry(text: str) -> str:
    """Verify the entry is non-blank UTF-8 text within the 1-200 character limit."""
    if not isinstance(text, str):
        raise ValueError("Entry must be a string.")
    if not text.strip():
        raise ValueError("Entry must not be empty or whitespace only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    text.encode("utf-8")
    char_count = len(text)
    if not (MIN_CHARS <= char_count <= MAX_CHARS):
        raise ValueError(
            f"Entry must be between {MIN_CHARS} and {MAX_CHARS} characters; got {char_count}."
        )
    return text


def write_entry(output_path: Path) -> Path:
    """Validate and write the entry text to output_path."""
    validated = validate_entry(ENTRY_TEXT)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(validated, encoding="utf-8")
    return output_path


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) > 1:
        print(f"Usage: {sys.argv[0]} [output_path]", file=sys.stderr)
        return 2
    target = Path(args[0]) if args else DEFAULT_OUTPUT
    write_entry(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
