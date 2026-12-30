"""One Image: The Cat Who Definitely Didn't Touch the Sofa.

Copies the bundled illustration (entry.png) to /output/entry.png
for the judge.
"""

import shutil
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # contest gate: at most 1 MiB, 1024x1024


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    data = source.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise SystemExit(f"{source.name} is not a PNG file")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"{source.name} is {len(data)} bytes, over the 1 MiB gate")
    destination = Path("/output/entry.png")
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
