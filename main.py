"""Meet Debit — Santa's backup reindeer, in one line."""

import os
from pathlib import Path

ENTRY = "Meet Debit — he only flies when the account is empty, which is every Christmas Eve."


def main() -> None:
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

# Revision: Fix badge and revise Meet Debit
