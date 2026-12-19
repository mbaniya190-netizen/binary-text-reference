#!/usr/bin/env python3
"""Convert between text and 8-bit binary (ASCII / UTF-8 bytes).

Usage:
    python binary_text.py encode "Hello"
    python binary_text.py decode "01001000 01101001"
"""
import sys


def text_to_binary(text: str) -> str:
    """Return space-separated 8-bit groups for each UTF-8 byte of `text`."""
    return " ".join(f"{b:08b}" for b in text.encode("utf-8"))


def binary_to_text(bits: str) -> str:
    """Decode space- or newline-separated 8-bit groups back into text."""
    groups = bits.split()
    if any(len(g) != 8 or set(g) - {"0", "1"} for g in groups):
        raise ValueError("Input must be groups of exactly 8 binary digits (0/1).")
    return bytes(int(g, 2) for g in groups).decode("utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("encode", "decode"):
        sys.exit(__doc__)
    mode, value = sys.argv[1], sys.argv[2]
    print(text_to_binary(value) if mode == "encode" else binary_to_text(value))
