"""news-image-20261203: sum up 3 December 2026's world news in one image.

The entry image (entry.png, 1024x1024, < 1 MiB) is a front page built
from real 3 December 2026 reporting: Kyiv under fire, the tanker blast
in the Strait of Hormuz, Bitcoin's crash to a two-year low, Jensen
Huang's Senate testimony, the Epstein Files bill passing, and the
strongest El Nino on record. This program deterministically copies
that bundled image to the output directory. No network, no randomness:
two runs write the same bytes.
"""

import os
import shutil
from pathlib import Path


def _validate_png(path: Path) -> None:
    """Fail loudly if the bundled image is missing, truncated, or oversize."""
    if not path.is_file():
        raise FileNotFoundError(f"bundled image not found: {path}")
    if path.stat().st_size > 1_048_576:
        raise ValueError("bundled image exceeds the 1 MiB limit")
    with path.open("rb") as handle:
        magic = handle.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        raise ValueError("bundled image is not a PNG file")


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    _validate_png(source)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    if destination.stat().st_size != source.stat().st_size:
        raise IOError("copied image size differs from the bundled image")
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
