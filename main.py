#!/usr/bin/env python3
"""Write the one-line grilled cheese recipe to entry.txt."""
import os

ENTRY = (
    "Spread 10g mayo outside 2 thick sourdough slices, press in 3g sesame seeds, "
    "fill edge-to-edge with 40g grated sharp cheddar and 30g Gruyère, "
    "low 3 min/side, lid last 1 min: nutty, shattering crust."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY
    assert 1 <= len(written) <= 200


if __name__ == "__main__":
    main()
