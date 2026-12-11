"""Read the frozen word tables used by the velocity and radial certificate generators."""
from hashlib import sha256
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "lean/QS/Data/TStar4.lean"
SHA256 = "6c21b94fee4b9b0a46c368689959f02afdfe53eb196bb5fa90a426ad64882773"


def read_source():
    data = SOURCE.read_bytes()
    if sha256(data).hexdigest() != SHA256:
        raise ValueError("unexpected sha256 for lean/QS/Data/TStar4.lean")
    return data.decode()
