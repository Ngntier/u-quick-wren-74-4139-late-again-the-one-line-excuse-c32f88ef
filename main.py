import os

EXCUSE = (
    "Sorry I'm late — I got stuck behind a man teaching his toddler "
    "to parallel park a trolley in the doorway, on attempt three."
)

# The bounty gate is a single sentence of 1-140 characters.
assert 1 <= len(EXCUSE) <= 140
assert EXCUSE.strip() == EXCUSE


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
