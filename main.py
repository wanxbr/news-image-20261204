"""Copy the rendered, self-contained news image to the competition output path."""

from pathlib import Path
import shutil


def main():
    entry = Path(__file__).resolve().parent / "assets" / "entry.png"
    output = Path("/output/entry.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(entry, output)


if __name__ == "__main__":
    main()
