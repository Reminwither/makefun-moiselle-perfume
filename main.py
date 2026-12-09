"""Write the bounty entry, limited to 280 characters, without a trailing newline.

The destination is entry.txt in MAKEFUN_OUTPUT_DIR, which defaults to /output.
"""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Madam Moiselle, inspired-by home blend: in 10 ml jojoba, "
    "add 2 drops bergamot, 2 mandarin, 1 orange blossom, 3 Turkish rose, "
    "2 jasmine, 1 ylang, then 2 patchouli, 2 vanilla, 1 tonka, 1 vetiver. "
    "Rest 7 days."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
