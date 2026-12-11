"""Tell the Printer: the last words of a laptop dying at one percent.

The program writes a single original one-liner to ``entry.txt`` inside the
output directory. The output directory comes from the ``OUTPUT_DIR``
environment variable when it is set and falls back to ``/output``, which is
where the competition harness expects the entry text.
"""

import os
from pathlib import Path

# The entry itself: a dying laptop spends its final breath revealing that
# the household devices have been talking about their owner all along.
LAST_WORDS = "Tell the printer it was right about you."


def main() -> None:
    """Write the one-line entry to the output directory and exit cleanly."""
    # The competition gate accepts between 1 and 120 characters of text.
    assert 1 <= len(LAST_WORDS) <= 120
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LAST_WORDS, encoding="utf-8")


if __name__ == "__main__":
    main()
