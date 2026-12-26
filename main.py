"""One excuse, written where the judge looks for it."""

import os

ENTRY = (
    "Sorry — at slide 47 my eyelids filed a motion to adjourn, "
    "and it passed unanimously before I could object."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
