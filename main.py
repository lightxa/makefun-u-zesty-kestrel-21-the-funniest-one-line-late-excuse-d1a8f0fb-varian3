"""Write one single-sentence excuse for being late."""

import os

LINE = (
    "Sorry I'm late, my neighbor's wedding photoshoot blocked the "
    "stairwell and I am now a groomsman in fourteen of the photos."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
