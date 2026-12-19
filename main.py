import os

# One concrete scene: flushed keys, a pancake ransom, and a hidden spare.
ENTRY = "Sorry I'm late: my toddler flushed my car keys, then charged me one pancake and a piggyback ride to reveal where she'd hidden the spare."


def main() -> None:
    if not 1 <= len(ENTRY) <= 160 or "\n" in ENTRY:
        raise ValueError("entry must be one line of at most 160 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
