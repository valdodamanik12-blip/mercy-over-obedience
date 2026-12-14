"""One-line entry: the alarm clock's own excuse, in 123 characters."""

import os

LINE = (
    "You set me for 5 A.M. after a 2 A.M. bedtime; I looked at you, "
    "looked at the snooze button, and chose mercy over obedience."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(LINE) <= 200 and LINE.strip() and "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
