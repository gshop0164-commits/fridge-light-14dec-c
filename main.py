import os

LINE = (
    "I lit the cold pork dumplings you ate over the sink at 3 a.m. "
    "'so they wouldn't waste' — blame Dad at breakfast; "
    "he labels his leftovers like crime evidence."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
