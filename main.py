#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review entry.

Writes one original Yelp review, written by a dog about bath time, to
entry.txt. Stdlib only. Output dir honours MAKEFUN_OUTPUT_DIR, else /output.
"""

import os

REVIEW = (
    "★★★★☆ The bath: warm water, free belly rubs, zero squirrels — "
    "but they washed off my best smells and now I smell like lavender and lies. "
    "One star docked for identity theft."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)

    # Gate: the entry must be 1-200 characters and not only whitespace,
    # and the file on disk must byte-match what we intended to write.
    if not (1 <= len(REVIEW) <= 200):
        print(f"error: entry is {len(REVIEW)} characters, must be 1-200", flush=True)
        return 1
    if not REVIEW.strip():
        print("error: entry is only whitespace", flush=True)
        return 1
    # A review is one line: reject any line break, so a multi-line draft
    # can never slip through as a "single line".
    if "\n" in REVIEW or "\r" in REVIEW:
        print("error: entry must be a single line", flush=True)
        return 1
    with open(path, "rb") as f:
        written = f.read()
    if written != REVIEW.encode("utf-8"):
        print("error: read-back mismatch in entry.txt", flush=True)
        return 1
    print(f"ok: {len(REVIEW)} characters, one line", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
