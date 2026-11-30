#!/usr/bin/env python3
"""Write one original one-line pitch for the Solana network to entry.txt."""
import os

LINE = "On Solana, a whole stadium can pay for hot dogs at once — every payment settling in under a second, for less than a cent."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
