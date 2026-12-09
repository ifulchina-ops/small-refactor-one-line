"""Small Refactor, 214 Files: One Line — entry program.

Writes one single-line commit message to /output/entry.txt.
Gate: UTF-8 text of 1 to 140 characters, not only white space.
"""

import os

# Equal + and - counts sharpen the joke: every line changed, the line
# count did not, and the only real difference is one letter (x -> y).
LINE = "refactor: rename x to y in 214 files (+12,408/-12,408); net progress: one letter"


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line length {len(LINE)} outside 1..140"
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert "214" in LINE, "line must mention the 214 files"

    # The gate counts characters; the leaderboard Size tiebreak counts
    # bytes, so keep the line plain ASCII (chars == bytes).
    assert LINE.isascii(), "line should stay ASCII so chars equal bytes"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

    # Round-trip check: what the judge reads must be exactly the line.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "written entry.txt does not match LINE"
    print(LINE)


if __name__ == "__main__":
    main()
