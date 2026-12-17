import os

ENTRY = "I ran payroll every minute instead of monthly — 43,200 paydays. By lunch Priya bought the building; she charges us rent now."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
