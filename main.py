#!/usr/bin/env python3
"""news-image-20261129 entry program.

Writes the day's news image to the output directory as entry.png.
The image ships in the repository as entry.png, composed by compose.py
from the day's verified stories and photos.
Deterministic: the same bytes come out on every run. No network.
"""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


def image_bytes() -> bytes:
    return (HERE / "entry.png").read_bytes()


def main() -> None:
    data = image_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise SystemExit("entry.png is not a PNG file")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.png").write_bytes(data)
    print(f"wrote entry.png ({len(data)} bytes)")


if __name__ == "__main__":
    main()
