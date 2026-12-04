from pathlib import Path

# The cat's honest review.

Path("/output/entry.txt").write_text(
    "Excellent heated furniture; unfortunately it snores, hugs without permission, and calls it bonding.",
    encoding="utf-8",
)
