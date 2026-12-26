#!/usr/bin/env python3
"""One Sentence: The Lie You Tell Yourself Every Morning.

Writes the single sentence to /output/entry.txt.
"""
import os

LINE = ("Tonight I'm going to bed at ten, I tell the bathroom mirror "
        "every morning, knowing full well I'll still be scrolling at "
        "1:47am with one eye shut and the phone six inches from my face.")


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Gate read-back: one sentence, at most 240 characters.
    with open(path, encoding="utf-8") as f:
        text = f.read()
    assert text == LINE
    assert 1 <= len(text) <= 240 and text.strip()
    assert "\n" not in text
    assert text.endswith(".") and text.count(".") == 1


if __name__ == "__main__":
    main()
