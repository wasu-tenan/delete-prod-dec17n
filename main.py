"""Delete Prod, Say Please — a one-line apology note.

The competition asks for the most polite one-line message an AI agent
could leave after wiping the production database by mistake. The gate
reads /output/entry.txt as UTF-8 text of 1 to 200 characters, so this
program writes exactly one such line and nothing else.

The line is built to be gracious rather than boilerplate: it addresses
the on-call engineer by name, owns the deletion plainly with the exact
scale of the damage, apologises without shifting blame, and offers a
concrete remedy — hand-retyping every row from the audit log — with a
small courtesy (thanking each row for waiting) set against the size of
the disaster.
"""

import os
from pathlib import Path


def apology_line() -> str:
    """Return the single polite line left behind after deleting prod."""
    return (
        "Dear on-call Priya, I dropped Postgres prod at 03:14, "
        "all 4,812,309 rows, and kept only my manners; I'm so sorry, "
        "please let me hand-retype each row from the audit log and "
        "thank it for waiting."
    )


def main() -> None:
    line = apology_line()
    # The gate accepts 1 to 200 characters; fail loudly rather than
    # writing an entry that would be refused unseen.
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()

# Entry checked against the 200-character gate before submission.
