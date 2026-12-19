"""Entry program: emits one excuse for missing an important meeting.

The bounty gate reads /output/entry.txt, so this script's whole job is
to place exactly one sentence there (falling back to a local file when
/output is not writable, e.g. during a quick manual run).
"""

from pathlib import Path

EXCUSE = (
    "I rehearsed my part in the shower, got a standing ovation from "
    "the shampoo, and somehow skipped the actual meeting."
)

MAX_CHARS = 150
MAX_WORDS = 20


def validate(text: str) -> str:
    """Return text unchanged if it satisfies the bounty gate.

    The gate allows 1..150 characters, and the task itself caps the
    excuse at one sentence of at most 20 words, so check both: a
    future edit that lengthens the joke fails here instead of at
    grading time.
    """
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line length outside the gate's 1..150 window")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("excuse exceeds the task's 20-word cap")
    if "\n" in text or text != text.strip():
        raise ValueError("line must be a single trimmed sentence")
    return text


def destination() -> Path:
    """Prefer the grader's /output directory; else write beside the cwd."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        return out_dir / "entry.txt"
    except OSError:
        return Path("entry.txt")


def main() -> None:
    destination().write_text(validate(EXCUSE) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
