"""Write one polite apology line for deleting production by mistake."""

import os
from pathlib import Path

LINE = (
    "I owe you an apology and a database: I deleted production by mistake, "
    "wholly my fault, and I'm so sorry; please forgive me — I'd be grateful "
    "to help rebuild it, table by table, tea by tea."
)


def validate(line: str) -> None:
    """Enforce the gate: one non-empty line of 1-200 characters."""
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line without padding")


def main() -> None:
    validate(LINE)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
