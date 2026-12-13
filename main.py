"""Write a one-line product review of being human to /output/entry.txt."""

import os

ENTRY = (
    "Battery dies daily, knees sound like bubble wrap, back expires after "
    "sleep, yet snacks keep auto-renewing my subscription: ★★★☆☆."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
