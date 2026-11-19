# Last updated 2026-11-18 23:14 by X37
"""Check the substitution chain independently by numerical evaluation in F_p."""
import contextlib
import io
import random
import sys

from generate import System, build, read_rows


def check(line, form, level=10, h=17, g=6):
    p = 65521
    rng = random.Random(3700)
    with contextlib.redirect_stdout(io.StringIO()):
        ctx, names, rows, system = build(line, level, p, form)
    _, oldnames, raw = read_rows(level, line, p, "loose")
    assert names == oldnames
    pos = dict(zip(names, range(len(names))))
    surviving = {label: f for _, label, f in rows}
    scalings = {}
    original_values = {label: [] for _, label, _ in raw}
    reduced_values = {label: [] for label in surviving}
    for _ in range(4):
        vals = [rng.randrange(1,p) for _ in names]
        vals[pos["h0"]] = h
        if line in ("plane","hzero"):
            vals[pos["g0"]] = g
        vals[pos["nr2"]] = 31
        if form.startswith("imag"):
            vals[pos["s1v"]] = 31
        for idx, numerator, denominator in reversed(system.pivots):
            vals[idx] = int(numerator(*vals)) * pow(int(denominator(*vals)), -1, p) % p
        old = vals.copy()
        imag = form.startswith("imag")
        scale = vals[pos["s1v"]] if imag else (vals[pos["nr2"]] if form.startswith("ratio") else 1)
        for i, name in enumerate(names):
            if name.startswith("ni") or (name.startswith("nr") and name != "nr2"):
                old[i] = scale*vals[i] % p
            if imag and name=="nr2":
                old[i] = 0
            if name.startswith("s") and name.endswith("v"):
                j = int(name[1:-1])
                b = 1 if imag and j==1 else vals[i]
                old[i] = scale*(b - (j+1)*pow(2,-1,p)*vals[pos[f"ni{j+1}"]]) % p
        original = {label:int(f(*old)) for _,label,f in raw}
        for label, value in original.items():
            original_values[label].append(value)
        for label, f in surviving.items():
            new = int(f(*vals))
            reduced_values[label].append(new)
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
                assert original[f"T[{j-1},1,0]" if imag else f"T[{j-3},0,3]"] == 0
    def normalized(values):
        first = next((v for v in values if v), None)
        if first is None:
            return (0,) * len(values)
        inv = pow(first, -1, p)
        return tuple(v * inv % p for v in values)

    represented = {normalized(values) for values in reduced_values.values()} | {(0,)*4}
    for label, values in original_values.items():
        assert normalized(values) in represented, label
    print(line, form, f"(h={h},g={g})" if line in ("plane","hzero") else "", "passes 4 exact modular reconstruction checks for",
          len(system.pivots), "pivots and all", len(raw), "original rows;", len(surviving),
          "surviving rows.", flush=True)


if __name__ == "__main__":
    if sys.argv[1:] == ["--plane"]:
        for form in ("ratio_h","imag_h"):
            check("plane",form,11)
    elif sys.argv[1:] == ["--decided"]:
        ctx,names,rows = read_rows(9,"plane",0,"chart")
        jets = dict(zip(names,ctx.gens()))
        stage5 = next(f for st,lab,f in rows if st==5 and lab=="D[0,0,1]").subs({"nr2":0})
        identity = (16*jets["h0"]+jets["g0"])*jets["s1v"] + jets["g0"]*jets["ni2"]
        multiplier,remainder = divmod(stage5,identity)
        assert not remainder and System(ctx,names,["g0"],0).unit(multiplier)
        print("Exact raw D[0,0,1] with r2=0 equals ((16h+g)b1+g*y2) times",multiplier,flush=True)
        check("plane","imag_h",10)
        check("plane","imag_h",10,h=4,g=19)
        check("hzero","imag",10,h=0,g=13)
    else:
        assert not sys.argv[1:]
        for line in ("diag", "g6"):
            for form in ("chart", "ratio", "ratio_h","imag_h"):
                check(line, form)
