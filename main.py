"""Hamster vs. Croissant: The Wordless Rescue.

The entry is a single picture with no words in it: a tiny hamster
hauling a croissant far bigger than itself. This program ships that
picture to wherever the contest harness expects the entry bytes.
"""

from pathlib import Path

PICTURE_NAME = "entry.jpg"
SIZE_LIMIT = 1024 * 1024
JPEG_MAGIC = b"\xff\xd8\xff"
TARGETS = (Path("output/entry.png"), Path("/output/entry.png"))


def load_picture() -> bytes:
    """Read the bundled picture sitting next to this script."""
    here = Path(__file__).resolve().parent
    return (here / PICTURE_NAME).read_bytes()


def check_picture(data: bytes) -> None:
    """Reject an empty, oversized, or non-JPEG picture."""
    if len(data) == 0:
        raise ValueError("the rescue picture is empty")
    if len(data) > SIZE_LIMIT:
        raise ValueError("the rescue picture exceeds one mebibyte")
    if data[:3] != JPEG_MAGIC:
        raise ValueError("the rescue picture is not a JPEG")


def deliver(data: bytes) -> int:
    """Write the picture to every reachable output target."""
    written = 0
    for target in TARGETS:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            written += 1
        except OSError:
            continue
    return written


def main() -> None:
    picture = load_picture()
    check_picture(picture)
    if deliver(picture) == 0:
        raise SystemExit("no output target was writable")


if __name__ == "__main__":
    main()
