#!/usr/bin/env python3
"""Strength Reduction - Replace expensive operations with cheaper equivalents."""
import sys, re

REDUCTIONS = [
    (r"(\w+)\s*\*\s*2", r"\1 << 1", "mul by 2 -> left shift"),
    (r"(\w+)\s*\*\s*4", r"\1 << 2", "mul by 4 -> left shift 2"),
    (r"(\w+)\s*\*\s*8", r"\1 << 3", "mul by 8 -> left shift 3"),
    (r"(\w+)\s*\*\s*16", r"\1 << 4", "mul by 16 -> left shift 4"),
    (r"(\w+)\s*\/\s*2", r"\1 >> 1", "div by 2 -> right shift"),
    (r"(\w+)\s*\/\s*4", r"\1 >> 2", "div by 4 -> right shift 2"),
    (r"(\w+)\s*%\s*2", r"\1 & 1", "mod 2 -> bitwise AND 1"),
    (r"(\w+)\s*%\s*4", r"\1 & 3", "mod 4 -> bitwise AND 3"),
    (r"(\w+)\s*%\s*8", r"\1 & 7", "mod 8 -> bitwise AND 7"),
    (r"(\w+)\s*\*\*\s*2", r"(\1 * \1)", "square -> self multiply"),
    (r"(\w+)\s*\*\s*0", r"0", "mul by 0 -> 0"),
    (r"(\w+)\s*\+\s*0", r"\1", "add 0 -> identity"),
    (r"0\s*\+\s*(\w+)", r"\1", "0 + x -> identity"),
    (r"(\w+)\s*\*\s*1", r"\1", "mul by 1 -> identity"),
]

def optimize(text):
    total = 0
    for pattern, replacement, name in REDUCTIONS:
        matches = len(re.findall(pattern, text))
        if matches:
            text = re.sub(pattern, replacement, text)
            print(f"  {name}: {matches} replacement(s)")
            total += matches
    return text, total

def main():
    if len(sys.argv) < 2:
        print("Usage: strength_red.py <file>"); sys.exit(1)
    with open(sys.argv[1]) as f:
        text = f.read()
    print("=== Strength Reduction ===")
    result, count = optimize(text)
    print(f"\nTotal reductions: {count}")
    if count:
        print(f"\n=== Optimized ===\n{result}")

if __name__ == "__main__":
    main()
