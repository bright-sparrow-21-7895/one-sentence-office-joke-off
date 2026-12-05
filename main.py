"""The One-Sentence Office Joke-Off entry.

One original office joke in exactly one sentence: our printer
has printed more resignation letters than reports this quarter,
making it the only employee whose output the boss actually
reads. Workplace-true, under 200 characters, no setup needed.
"""

import os

# Exactly one sentence: the gate rejects a second full stop's worth of joke.
ENTRY = "Our printer has printed more resignation letters than reports this quarter — it's the only employee whose output the boss actually reads."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
