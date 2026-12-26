import os

ENTRY = (
    "You leaned your whole weight on me through a kerb-deep puddle and "
    "tilted me into a 40mph gust to save your hair before your 9am "
    "meeting, so I flipped: I'm waterproof, not load-bearing."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
