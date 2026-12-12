from pathlib import Path

LINE = (
    "Restart required: this update moves one icon 2 pixels, so I "
    "waited until your thesis, 40 unsaved tabs and a 99% render "
    "were all on screen. [Now] [Pretend later]"
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
