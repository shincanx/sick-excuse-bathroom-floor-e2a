"""Bathroom Floor Agreement — entry for the funniest excuse for calling in sick."""

import os

ENTRY_TEXT = (
    "The gas-station sushi and I reached an agreement at 3 a.m.: "
    "it gets my dignity, I get the bathroom floor, and work gets neither of us."
)


def resolve_output_dir():
    """Return the grader-provided output directory, with a local fallback."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"


def write_entry(output_dir):
    """Write the final one-line excuse to entry.txt inside output_dir."""
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    return entry_path


def main():
    write_entry(resolve_output_dir())


if __name__ == "__main__":
    main()
