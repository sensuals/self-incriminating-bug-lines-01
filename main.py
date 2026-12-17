"""Self-Incriminating Bug Lines entry.

Writes exactly one bug-report subject line to /output/entry.txt.
The reporter in the line is plainly the one who caused the problem,
and the line is fixed, so every sandbox run writes the same bytes.
"""

from pathlib import Path

ENTRY = (
    "[BUG] The app locked me out of my own house after I changed "
    "the code and told nobody, including me"
)
DESTINATION = Path("/output/entry.txt")
MAX_CHARS = 200


def check_entry(text: str) -> None:
    """Enforce the contest gate: one line of 1 to 200 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def render_entry() -> str:
    """Return the fixed subject line after validating it."""
    text = " ".join(ENTRY.split())
    check_entry(text)
    return text


def main() -> None:
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(render_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
