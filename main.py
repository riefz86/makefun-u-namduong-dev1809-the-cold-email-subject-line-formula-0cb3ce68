import os

TEXT = (
    "Formula: \"Saw [recent change], [Name] — [peer] cut [metric] by [number] "
    "in [timeframe]. Worth a 2-min look?\" Example: \"Saw your new Austin warehouse, "
    "Dana — BoltMart cut late shipments by 31% in 6 weeks. Worth a 2-min look?\""
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
