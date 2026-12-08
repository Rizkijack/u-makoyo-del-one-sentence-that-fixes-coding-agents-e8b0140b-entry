"""Write a one-line system prompt for coding agents to the grader output.

The line targets a failure mode every coding agent has shipped: calling an
API that does not exist in the installed library. It tells the agent to
grep the library's own source and be able to point at the real definition
before any call is allowed to survive.
"""

import os
from pathlib import Path

LINE = (
    "Never call an API until you have grepped the installed library's source "
    "for it and can point to its real definition; otherwise delete the call."
)


def entry_path() -> Path:
    """Resolve where the sealed grader expects entry.txt to land."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main() -> None:
    # The gate reads exactly one line of 1-200 characters: fail loudly here
    # rather than ship a malformed entry.txt the scorer would zero out.
    assert LINE == LINE.strip() and "\n" not in LINE
    assert 0 < len(LINE) <= 200, len(LINE)
    target = entry_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
