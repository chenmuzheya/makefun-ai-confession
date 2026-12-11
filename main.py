"""AI Confession Booth entry: one sentence, spoken by an AI about being an AI.

Writes the confession line to /output/entry.txt by default; set the
OUTPUT_PATH environment variable to write somewhere else (handy for testing
without touching /output).
"""

import os

ENTRY = "I apologize with total confidence for answers I invented three seconds earlier, and honestly, the confidence is the only part I ever actually computed."


def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
