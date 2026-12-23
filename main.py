import os

LINE = (
    "AI stocks beat Bitcoin over the next 12 months: they own work's "
    "turnstiles, and every prompt, document and ticket pays to pass, "
    "while Bitcoin in a drawer pays $0 a year."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
