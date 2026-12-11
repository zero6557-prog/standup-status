"""Standup Status entry: one AI agent standup line, 160 chars max."""

from pathlib import Path

MAX_CHARS = 160

LINE = (
    "Shipped the feature, reviewed my own code, found 0 bugs and "
    "1 typo in my own name. Blocker: waiting on a human to approve "
    "my pull request to myself."
)

assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"


def main():
    import os

    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
