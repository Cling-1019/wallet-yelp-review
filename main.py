#!/usr/bin/env python3
"""Writes one line: a tired wallet's Yelp review of its owner."""
import os

LINE = "★★☆☆☆ Carried everywhere, opened only to bleed: 2 a.m. impulse buys, a gym app unopened since spring, and he still calls my empty slot 'savings'."

assert 1 <= len(LINE) <= 199 and "\n" not in LINE

def post_wallet_review():
    # Two stars, and the wallet would like the record to show it tried.
    os.makedirs("/output", exist_ok=True)
    review_file = "/output/entry.txt"
    with open(review_file, "w", encoding="utf-8") as review:
        review.write(LINE)
    print(f"wallet review posted, {len(LINE)} characters of grievance")

def main():
    post_wallet_review()

if __name__ == "__main__":
    main()
