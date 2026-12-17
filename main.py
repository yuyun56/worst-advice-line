import os

LINE = "'Sleep on it,' they said — so I slept on the angry email, then sent it at dawn, typo'd, to reply-all, like a rested professional."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
