# Last updated 2026-11-18 21:35 by X37
"""Check the substitution chain independently by numerical evaluation in F_p."""
import contextlib
import io
import random
import sys

from generate import build, read_rows


def check(line, form, level=10):
    p = 65521
    rng = random.Random(3700)
    with contextlib.redirect_stdout(io.StringIO()):
        ctx, names, rows, system = build(line, level, p, form)
    rawctx, oldnames, raw = read_rows(level, line, p, "loose")
    assert names == oldnames
    pos = dict(zip(names, range(len(names))))
    surviving = {label: f for _, label, f in rows}
    scalings = {}
    for _ in range(4):
        vals = [rng.randrange(1,p) for _ in names]
        vals[pos["h0"]] = 17
        vals[pos["nr2"]] = 31
        for idx, numerator, denominator in reversed(system.pivots):
            vals[idx] = int(numerator(*vals)) * pow(int(denominator(*vals)), -1, p) % p
        old = vals.copy()
        scale = vals[pos["nr2"]] if form.startswith("ratio") else 1
        for i, name in enumerate(names):
            if name.startswith("ni") or (name.startswith("nr") and name != "nr2"):
                old[i] = scale*vals[i] % p
            if name.startswith("s") and name.endswith("v"):
                j = int(name[1:-1])
                old[i] = scale*(vals[i] - (j+1)*pow(2,-1,p)*vals[pos[f"ni{j+1}"]]) % p
        original = {label:int(f(*old)) for _,label,f in raw}
        for label, f in surviving.items():
            new = int(f(*vals))
            a = original[label]
            assert bool(a) == bool(new), label
            if new:
                # Clearing denominators and primitive normalizations are scalar units at fixed h,r.
                ratio = a * pow(new,-1,p) % p
                assert scalings.setdefault(label, ratio) == ratio, label
        removed = [idx for idx, _, _ in system.pivots]
        assert len(set(removed)) == len(removed)
        # Named raw rows must vanish after reconstructing the variable they solve.
        for j in range(1, level-3):
            assert original[f"D[{j-1},0,1]"] == 0
            if j >= 3:
                assert original[f"T[{j-3},0,3]"] == 0
    print(line, form, "passes 4 exact modular reconstruction checks for",
          len(system.pivots), "pivots and", len(surviving), "surviving rows.", flush=True)


if __name__ == "__main__":
    for line in ("diag", "g6"):
        for form in ("chart", "ratio", "ratio_h"):
            check(line, form)
