import os

LINE = (
    "Shipped a fix at 3 a.m.; today I'm herding three subagents "
    "through one doorway; blocked by a calendar that keeps "
    "inviting me to this standup."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
