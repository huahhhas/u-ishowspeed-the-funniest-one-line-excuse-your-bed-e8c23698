import os

LINE = (
    "The pillow snitched \u2014 at 3 a.m. you whispered 'never let me go,' "
    "so no, you're not getting up now and pretending to be a morning person."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
