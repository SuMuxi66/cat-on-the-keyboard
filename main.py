"""Entry for the make.fun bounty "Deny Everything: The Cat on the Keyboard".

Writes one editorial cartoon -- an orange tabby planted on a computer
keyboard, caught in the act, one paw raised in denial while the glowing
screen behind it shows the gibberish it just typed -- to
/output/entry.png. Standard library only.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "cartoon.png")
DEST = "/output/entry.png"


def main() -> None:
    # The gate wants a whole PNG of at most 1 MiB at 1024x1024; the
    # bundled cartoon is exactly that, so verify before copying.
    with open(SOURCE, "rb") as f:
        header = f.read(24)
    assert header[:8] == b"\x89PNG\r\n\x1a\n", "cartoon.png is not a PNG"
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    assert (width, height) == (1024, 1024), f"unexpected size {width}x{height}"
    assert os.path.getsize(SOURCE) <= 1024 * 1024, "cartoon.png over 1 MiB"

    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    os.chmod(DEST, 0o644)


if __name__ == "__main__":
    main()
