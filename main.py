#!/usr/bin/env python3
"""Write the one-line joke to /output/entry.txt for make.fun.

Bounty: Viral AI One-Line Jokes
Slug: u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee
"""
import os

ENTRY = "I asked my AI to write a joke about itself, and it sent me a therapy bill."

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} chars to {path}")

if __name__ == "__main__":
    main()
