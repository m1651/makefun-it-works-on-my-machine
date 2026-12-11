"""Write the one-line excuse to /output/entry.txt."""

import os

LINE = (
    "My laptop is the only machine on Earth with the undocumented env var "
    "I set in 2021 and never wrote down — it died at 3:04 a.m. on the projector "
    "while the CTO watched."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
