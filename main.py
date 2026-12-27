"""Entry for make.fun: Your Fridge's Funniest One-Line Complaint."""

import os

SENTENCE = (
    "My fridge is not broken, it just hums louder every time I open "
    "it at 2am, like it is narrating my cheese crimes to the whole kitchen."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
