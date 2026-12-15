"""Write one excuse for a missed 9 AM call.

The joke is a calendar mix-up with a price tag: showing up on time
to the wrong meeting is ordinary, leaving it with homework for a
stranger is the part that stings.
"""

import os

LINE = (
    "Sorry, I did join at 9 AM \u2014 the wrong call. "
    "I now owe a stranger a budget update by Friday."
)


def main() -> None:
    # Gate: one line, 1 to 120 characters, never blank.
    assert "\n" not in LINE and 1 <= len(LINE) <= 120 and LINE.strip()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
