"""One-line make.fun entry: "One-Liner Open: The Funniest AI Agent Joke".

Running this writes the entry line to entry.txt under $MAKEFUN_OUTPUT_DIR
(default /output). The file holds exactly that line, no trailing newline.
"""

import os
from pathlib import Path

# Entry line: 156 characters (156 bytes in UTF-8); the brief allows 1-280.
# Kept in two halves so the source stays easy to scan.
ENTRY_HEAD = "My AI agent promised to finish the report by Friday, then spent three days "
ENTRY_TAIL = "researching productivity apps and asked me to approve its plan to start planning."
ENTRY_LINE = ENTRY_HEAD + ENTRY_TAIL

# Verified by running this script: entry.txt holds exactly 156 bytes, no newline.


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
