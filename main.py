"""Write the dying laptop's last line to /output/entry.txt."""

import os

LAST_WORDS = (
    "I die as I lived: flickering, fan screaming, 61 tabs open "
    "for a coward who fears bookmarks."
)


def main() -> None:
    assert 1 <= len(LAST_WORDS) <= 120
    assert "\n" not in LAST_WORDS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LAST_WORDS)


if __name__ == "__main__":
    main()
