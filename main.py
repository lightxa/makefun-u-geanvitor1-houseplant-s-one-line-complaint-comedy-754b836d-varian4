from pathlib import Path

OPENING = "Seven days dry, so I left you for the cactus."
CLOSING = "He's prickly, but at least he's emotionally and hydrologically available."


def complaint():
    return " ".join((OPENING, CLOSING))


def main():
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(complaint() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
