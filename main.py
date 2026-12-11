#!/usr/bin/env python3
"""Write the winning sentence to /output/entry.txt"""
import os
import sys

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    
    sentence = "Make each badge tier require a minimum active streak to mint, so users must check in daily to unlock higher badges, tying badge growth to daily habit."
    
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(sentence)
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
