"""Write the original square ramen illustration for the program/v1 renderer."""
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'artwork.jpg'
OUTPUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('/output/entry.png')
LIMIT = 1_048_576


def main():
    if not SOURCE.is_file():
        raise FileNotFoundError(SOURCE)
    with SOURCE.open("rb") as stream:
        if stream.read(2) != b"\xff\xd8":
            raise ValueError("Artwork is not JPEG")
    if SOURCE.stat().st_size > LIMIT:
        raise ValueError('Artwork exceeds the 1 MiB competition limit')
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f'Rendered {OUTPUT} ({OUTPUT.stat().st_size} bytes)')


if __name__ == '__main__':
    main()
