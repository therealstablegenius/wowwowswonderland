"""Reassemble and verify the original cast guides using only Python 3."""

from hashlib import sha256
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
ORIGINALS = (
    ("meet-the-alphabet-characters", "Meet the Alphabet Characters.pdf", 5,
     "719ac78679c238cf4980e3538f74fb7cbebe019e827eedf45e8c5d47ff19bc27"),
    ("characters", "Characters.pdf", 4,
     "bddf19445ce59a400b7dff3e38dec9f8d38f0c797954b793b2432cfd07616b82"),
)


def restore(stem, filename, count, expected):
    target = ROOT / "restored" / filename
    if target.exists():
        if sha256(target.read_bytes()).hexdigest() != expected:
            raise ValueError(f"Different file already exists. Move it first: {target}")
        print(f"Already verified: {filename}")
        return

    parts = [ROOT / stem / f"{stem}.pdf.{n:03d}" for n in range(1, count + 1)]
    content = b"".join(part.read_bytes() for part in parts)
    if sha256(content).hexdigest() != expected:
        raise ValueError(f"Check the numbered parts for {filename}. SHA-256 mismatch.")
    target.parent.mkdir(exist_ok=True)
    with target.open("xb") as stream:
        stream.write(content)
    print(f"Restored and verified: {filename}")


if __name__ == "__main__":
    try:
        for guide in ORIGINALS:
            restore(*guide)
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
