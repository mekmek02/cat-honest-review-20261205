"""One Line Only: Your Cat's Honest Review of You.

The cat reviews its human like a harsh critic: a two-star verdict, the
ownership twist (he insists the cat is his), one concrete feline detail
(the ankle offered under the duvet to the cat's teeth nightly), and the
closing verdict that training works. The program deterministically
writes the entry text to entry.txt in the output directory (/output
when present, otherwise ./output).
"""

import os
from pathlib import Path

ENTRY = (
    "Two stars: insists I'm his cat, yet nightly offers his ankle "
    "under the duvet to my teeth. Training works."
)

# The gate accepts UTF-8 text of 1 to 120 characters.
assert 1 <= len(ENTRY) <= 120


def output_dir() -> Path:
    configured = os.environ.get("OUTPUT_DIR")
    if configured:
        return Path(configured)
    root_output = Path("/output")
    if root_output.is_dir():
        return root_output
    return Path("output")


def main() -> None:
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
