"""Reconstruct Lean tables from the emitted lists, including their order.

Run from the root with swarm/sw run X262 swarm/X262/compare.py [root]
where root defaults to the current checkout. Optionally add --blocks OLD NEW
with two scratch roots containing guarded row N for b = 64,256,1024.
"""
import argparse
import re
import subprocess
from pathlib import Path

BASE = "4adc7b57ab2e4c10acd3d28a78fa798d68fb5302"
QS = Path("lean-pressure/QS")
DATA = QS / "Data"


def old(path):
    return subprocess.check_output(["git", "show", f"{BASE}:{path}"]).decode()


def unpack(files):
    """Read each referenced literal chunk once, preserving its exact text."""
    result = {}
    for text in files:
        chunks, scales = {}, {}
        for decl in text.split("\n\n"):
            if not decl.startswith("def "):
                continue
            name, body = decl[4:].split(" : ", 1)
            if body.startswith("CPoly :=\n  ["):
                assert name not in chunks
                chunks[name] = body
            elif name.endswith("_N"):
                assert name[:-2] not in scales
                scales[name[:-2]] = int(body.removeprefix("ℕ := nat_lit "))
            else:
                assert name.endswith("_T") and name[:-2] not in result, name
                prefix = "List ((ℕ × ℕ) × CPoly) :=\n  ["
                assert body.startswith(prefix) and body.endswith("]")
                entries = []
                contents = body[len(prefix):-1]
                for item in contents.split(",\n    ") if contents else []:
                    k = re.fullmatch(r"\(\(nat_lit (\d+), nat_lit (\d+)\), List.flatten \[([\w, ]+)\]\)", item)
                    assert k, item
                    entries.append(((int(k[1]), int(k[2])), [chunks.pop(c) for c in k[3].split(", ")]))
                result[name[:-2]] = (scales.pop(name[:-2]), entries)
        assert not chunks and not scales
    return result


def compare_tables(root):
    paths = subprocess.check_output(["git", "ls-tree", "-r", "--name-only", BASE, str(DATA)]).decode().splitlines()
    before = unpack(old(p) for p in paths if "/PressureQuartic" in p)
    for name in ("a4", "b4"):
        scale, left = before.pop(name + "p1")
        other_scale, right = before.pop(name + "p2")
        assert scale == other_scale > 0
        before[name] = scale, left + right
    files = sorted((root / DATA).glob("PressureQuartic*.lean"))
    after = unpack(p.read_text() for p in files)
    assert before.keys() == after.keys(), before.keys() ^ after.keys()
    keys = terms = 0
    for name, (scale, rows) in sorted(after.items()):
        assert before[name] == (scale, rows), name
        order = [k for k, _ in rows]
        assert order == sorted(set(order)), name
        count = sum(chunk.count("Int.") for _, chunks in rows for chunk in chunks)
        terms += count
        keys += len(rows)
        print(name, "scale", scale, "terms", count, "keys", order)
    print("Identical:", len(after), "tables,", keys, "entries,", terms, "terms in", len(files), "files")
    for p in paths + [str(QS / "Lib/RowLiftRates.lean")]:
        if "/RowLift" in p or "/PressureInputRow3Data" in p:
            strip = lambda s: re.sub(r"(?m)^(\S+\.(?:py|lean)) [0-9a-f]{64}", r"\1", s)
            assert strip(old(p)) == strip((root / p).read_text()), p
    print("RowLift data and rates and PressureInputRow3 data agree up to source hashes.")


def compare_blocks(before, after):
    for b in (64, 256, 1024):
        for kind in ("Data", "Chk", "Fin"):
            stem = f"RowLiftB{b}{kind}"
            def declarations(files):
                return [d for path in files for d in path.read_text().split("\n\n")
                        if d.startswith(("def ", "theorem "))]
            original = declarations(sorted((before / QS / "Lib").glob(stem + "*.lean")))
            current = declarations([after / DATA / (stem + ".lean")])
            assert current and current == original, stem
            print(stem, "identical declarations in order:", len(current))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", type=Path, default=Path("."))
    parser.add_argument("--blocks", nargs=2, type=Path)
    args = parser.parse_args()
    compare_tables(args.root)
    if args.blocks:
        compare_blocks(*args.blocks)
