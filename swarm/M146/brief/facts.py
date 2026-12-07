"""M146 brief writer: the facts stated in swarm/M146/attach/rows/README.md and in the statement, checked on the files
with the lane-facing loader (standard library only)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "swarm/M146/attach/rows"))
import laurent as L  # noqa: E402

d = L.load(ROOT / "swarm/M146/attach/rows")
ix = {n: i for i, n in enumerate(L.ALL)}
L5 = ("hFFFF", "mFFF", "mFFG", "mFGG", "mGGG")


def occurs(f, n):
    return any(ex[ix[n]] for ex in f)


r0 = d.chart["R0_Xi"]
assert [(ex, c) for ex, c in r0.items() if ex[ix["hFFF"]]] == [(tuple(int(n == "hFFF") for n in L.ALL), -1)]
assert not any(occurs(r0, n) for n in L5)
e2 = {ex: c for ex, c in r0.items() if ex[ix["e"]] == 2}
want = tuple({"t": 2, "c": 1, "d": 1, "e": 2}.get(n, 0) for n in L.ALL)
assert e2 == {want: -16} and max(ex[ix["e"]] for ex in r0) == 2
print("R0 = Xi_4 - hFFF, Xi_4 free of hFFF and of the level-5 constants; eta^2 coefficient -16 c d t^2")
assert d.D(r0) != {}
print("D(R0) != 0: Xi_4 is not a first integral of D;", len(d.D(r0)), "terms")
for f in (d.A, d.field["e"]):
    assert not any(occurs(f, n) for n in L5 + ("hFFF",))
assert all(not occurs(d.field[k], n) for k in L.CHART for n in L5 + ("hFFF",))
print("the field (A, D_e and the rest) is free of hFFF and the level-5 constants")
for name in L.ROWS[1:]:
    assert max(sum(ex[ix[n]] for n in L5) for ex in d.chart[name]) == 1
print("R1..R7 are affine in the level-5 constants")
deg = {n: max(ex[ix["e"]] for ex in d.chart[n]) for n in L.ROWS}
assert deg == {"R0_Xi": 2, "R1_W12": 2, "R2_W21": 2, "R3_H04": 3, "R4_H13": 3, "R5_H22": 2, "R6_H31": 3, "R7_H40": 3}
assert max(ex[ix["e"]] for ex in d.field["e"]) == 1
print("eta-degrees:", deg, "; D_e affine in eta")
fl = {k: len(f) for k, f in d.field.items()}
print("field term counts", fl, "A", len(d.A), "; rows", {n: len(d.chart[n]) for n in L.ROWS})
print("PASS")
