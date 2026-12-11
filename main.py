#!/usr/bin/env python3
"""Write the winning sentence to /output/entry.txt with runtime validation."""
import os
import sys
import re

SENTENCE = (
    "Make each badge tier require a minimum active streak to mint, "
    "so users must check in daily to unlock higher badges, "
    "tying badge growth to daily habit."
)

def validate_sentence(s: str) -> None:
    """Validate the sentence meets all gate requirements."""
    # UTF-8 check (encode/decode roundtrip)
    s.encode("utf-8").decode("utf-8")
    
    # Length: 1-240 characters
    if not (1 <= len(s) <= 240):
        raise ValueError(f"Length {len(s)} not in 1..240")
    
    # Not only whitespace
    if not s.strip():
        raise ValueError("Only whitespace")
    
    # Exactly one sentence: ends with single period, no other sentence-ending punctuation
    # Count sentence-ending punctuation marks
    sentence_endings = s.count(".") + s.count("!") + s.count("?")
    if sentence_endings != 1:
        raise ValueError(f"Must be exactly one sentence, found {sentence_endings} endings")
    if not s.endswith("."):
        raise ValueError("Must end with a period")
    
    # No trailing newline (shouldn't happen since we control the string, but guard anyway)
    if s.endswith("\n") or s.endswith("\r"):
        raise ValueError("Trailing newline detected")

def main():
    validate_sentence(SENTENCE)
    
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
