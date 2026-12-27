"""Write the one-line entry for the make.fun Song on Repeat bounty."""

import os

ENTRY = (
    "Radiohead's 'Let Down': three years of 2 a.m. replays, one earbud in, "
    "following the harmony that peels left from Thom in the last chorus."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
