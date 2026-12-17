"""Deny Everything: The Cat on the Keyboard.

Writes the entry picture (cat.png, shipped in this repository) to
entry.png in the output directory.
"""

import os
from pathlib import Path

TITLE = "Sworn innocent, paw still on the keys"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "cat.png"
    data = source.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError(f"{source} is not a PNG file")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.png").write_bytes(data)
    print(f"{TITLE}: wrote {len(data)} bytes to {out_dir / 'entry.png'}")


if __name__ == "__main__":
    main()
