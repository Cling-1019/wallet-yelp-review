#!/usr/bin/env python3
"""Writes one line: a tired wallet's Yelp review of its owner."""
import os

LINE = "★★☆☆☆ Carried everywhere, opened only to bleed: 2 a.m. impulse buys, a gym app unopened since spring, and he still calls my empty slot 'savings'."

assert 1 <= len(LINE) <= 199 and "\n" not in LINE

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE, len(LINE))

if __name__ == "__main__":
    main()
