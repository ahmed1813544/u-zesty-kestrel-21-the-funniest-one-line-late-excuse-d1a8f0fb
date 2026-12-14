"""Write one short, funny, single-sentence excuse for being late.

The entry is a single sentence: a real-sounding excuse with one sharp,
unexpected twist. It is written verbatim to /output/entry.txt.
"""

import os

EXCUSE = "I got stuck behind a funeral procession, and honestly it felt rude to overtake the dead."

def main():
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 160, "entry must be 1-160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
