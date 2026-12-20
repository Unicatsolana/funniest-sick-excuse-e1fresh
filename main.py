"""Write the one-line sick-day excuse entry."""

import os

LINE = (
    "I can't come in: my stomach called an emergency meeting, "
    "and unlike ours, everyone showed up."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
