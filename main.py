import os

ENTRY_TEXT = "Two stars: he smells like other dogs, arrives at noon, and still won't explain himself."


def entry_path():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, "entry.txt")


def main():
    with open(entry_path(), "w", encoding="utf-8", newline="") as entry_file:
        entry_file.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
