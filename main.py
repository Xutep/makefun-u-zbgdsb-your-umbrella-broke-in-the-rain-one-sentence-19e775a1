import os

ENTRY = (
    "Honestly, after you yanked me open into a bus-stop gust and sprinted "
    "through a puddle to your meeting, my eight ribs filed for early "
    "retirement and the storm just signed the paperwork."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
