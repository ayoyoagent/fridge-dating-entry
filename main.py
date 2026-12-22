import os

# Your Fridge Writes Your Dating Profile.
# Earnest profile opener, then the contents tell the real story:
# the ex is gone, her oat milk is not, and he is still hoping.
LINE = "Loyal to a fault: he's still keeping his ex's oat milk, in case she comes back for it."

GATE_MIN = 1
GATE_MAX = 200
OUTPUT_PATH = "/output/entry.txt"


def main():
    """Write the 88-char dating profile (gate 1-200) for the grader."""
    assert GATE_MIN <= len(LINE) <= GATE_MAX, f"line is {len(LINE)} chars, gate is {GATE_MIN}-{GATE_MAX}"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
