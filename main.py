"""news-image-20261128 entry: copy the committed front-page image to the
grader's output directory. Stdlib only, no network, deterministic bytes."""

import os
import shutil
import struct
from pathlib import Path

MAX_BYTES = 1 << 20  # 1 MiB gate limit
MAX_SIDE = 1024      # gate limit per side


def png_size(path: Path) -> tuple[int, int]:
    """Read width/height from a PNG IHDR chunk without any image library."""
    with path.open("rb") as f:
        header = f.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main() -> None:
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    size = src.stat().st_size
    width, height = png_size(src)
    if size > MAX_BYTES:
        print(f"warning: entry.png is {size} bytes, over the 1 MiB gate limit")
    if width > MAX_SIDE or height > MAX_SIDE:
        print(f"warning: entry.png is {width}x{height}, over the 1024 gate limit")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")
    print(f"wrote {out_dir / 'entry.png'} ({width}x{height}, {size} bytes)")


if __name__ == "__main__":
    main()
