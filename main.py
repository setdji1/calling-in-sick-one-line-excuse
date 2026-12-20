import os

ENTRY = (
    "Sorry, I can't come in \u2014 my fever is so high that even my dreams "
    "just called in sick and left me unsupervised."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
