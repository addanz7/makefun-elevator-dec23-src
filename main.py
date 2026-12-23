import os

ENTRY = "I stopped between 7 and 8 because the man from 7 jabs my door-close button like it owes him money — today, I collected."


def main():
    assert ENTRY.strip() and "\n" not in ENTRY and len(ENTRY) + 1 <= 160
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
