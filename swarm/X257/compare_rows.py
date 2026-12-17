"""Verify the disk table consolidation against the pinned job's source.

Run at the repository root with swarm/sw run X257 swarm/X257/compare_rows.py.
The comparison reads the Lean source directly and does not import the generators.
"""
from hashlib import sha256
from pathlib import Path
import re
import subprocess

BASE = "9e8082f1d69d6ffeeeea530068860c94c99ac704"
DATA = Path("lean-pressure/QS/Data")
TERM = re.compile(r"\(Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)")


def old(path):
    return subprocess.check_output(["git", "show", f"{BASE}:{path}"])


def body(src):
    return src.split(b"noncomputable section\n\n", 1)[1].rsplit(
        b"\n\nend\n\nend QS.PressurePlace.Quintic", 1)[0]


def unpack(src, name):
    """Expand List.flatten in the stated order and decode signed coefficients."""
    raw, order = src.decode().split(f"def {name} : CPoly := List.flatten [\n  ")
    blocks = {}
    for block in raw.strip().split("\n\n"):
        label, terms = block.split(" : CPoly :=\n  [")
        assert label.startswith("def " + name + "_") and terms.endswith("]")
        key = label[4:]
        assert key not in blocks
        blocks[key] = []
        for term in terms[:-1].split(",\n    "):
            sign, val, code = TERM.fullmatch(term).groups()
            coeff = int(val) if sign == "ofNat" else -int(val) - 1
            blocks[key].append((coeff, int(code)))
    assert order.endswith("]")
    labels = order[:-1].split(",\n  ")
    assert labels == list(blocks)
    return [t for label in labels for t in blocks[label]]


def main():
    for row in ("42", "Q4"):
        path = DATA / f"ClockDiskInputRow{row}.lean"
        assert old(path) == path.read_bytes()
        print(row, "module byte-identical")
    for row, parts in (("52", 5), ("54", 1)):
        prefix = f"ClockDiskInputRow{row}"
        path = DATA / f"{prefix}.lean"
        sources = [old(DATA / f"{prefix}Part{i}.lean") for i in range(1, parts + 1)]
        sources.append(old(path))
        prior = b"\n\n".join(map(body, sources))
        current = body(path.read_bytes())
        assert prior == current, f"Lean definitions of {row} changed"
        terms = unpack(current, f"row{row}")
        assert unpack(prior, f"row{row}") == terms
        assert all(t[1] < u[1] for t, u in zip(terms, terms[1:]))
        print(row, len(terms), "ordered terms identical, definitions SHA256",
              sha256(current).hexdigest())


if __name__ == "__main__":
    main()
