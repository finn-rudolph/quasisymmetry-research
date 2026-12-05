"""Physical finite forcing rows, directly from the independent X84 referee equations.

The only common utilities with affine_graph are rational coefficient storage
and scalar substitution. Own converts the raw Laurent monomials and constructs
the physical speed field before the two descriptions are compared.
"""
from collections import defaultdict
from functools import lru_cache
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "review" / "F"))
from own_fin import Own, PROF


DIVIDED = {"J", "I", "B"}
NORMALIZATION = {"H30":4,"W30":5,"W31":5,"H41":6,"H42":6}


@lru_cache(None)
def physical_engine(order):
    return Own(order, {p:p for p in PROF if p != "omF"})


def frozen(ch, name):
    # With e frozen rather than e=t, remove E log(t^j) from the physical derivative.
    return ch.r.red(ch.E(ch.row(name))-2*NORMALIZATION[name]*ch.s*ch.row(name))


def physical_row(ch, key):
    if key == "J":
        return ch.r.red(3*frozen(ch,"H30")+ch.row("W31"))
    if key == "I":
        return ch.r.red(frozen(ch,"W30")-2*ch.row("H41"))
    if key == "B":
        return ch.r.red(frozen(ch,"W31")-4*ch.row("H42"))
    if key.startswith("D"):
        return frozen(ch,key[1:])
    return ch.row(key)


def physical_tables(order, sc, keys):
    """Coefficient of n^i z^j A^a after T=w A^2/(F_b+n); all profiles are free."""
    ch = physical_engine(order+int(any(k in DIVIDED for k in keys)))
    w = sc.from_expr(4)-sc.val["omF"]
    sc.val.update({"w":w,"iw":sc.O/w})
    fb = sc.val["U"]+sc.val["V"]-sc.from_expr(16)*sc.val["U"]*sc.val["V"]
    assert w.n and fb.n
    tau = w/fb
    names = ch.r.names
    normals = [names.index(k) for k in ("n","z","A","T")]
    params = [i for i in range(len(names)) if i not in normals]
    kept = [names[i] for i in params]
    result = {}
    for key in keys:
        limit = order+int(key in DIVIDED)
        groups = defaultdict(dict)
        for exp, coef in physical_row(ch,key).terms():
            i,j,a,t = (int(exp[b]) for b in normals)
            if i+j+a+2*t <= limit:
                groups[i,j,a,t][tuple(exp[b] for b in params)] = coef
        out = {}
        for (i,j,a,t), data in groups.items():
            p = sc.scalar(data,kept)*tau**t
            for b in range(1 + (limit-i-j-a-2*t if t else 0)):
                mon = (i+b,j,a+2*t)
                term = p if not b else p*sc.from_expr((-1)**b*comb(t+b-1,b))/fb**b
                out[mon] = out.get(mon,sc.Z)+term
        out = {m:p for m,p in out.items() if p.n}
        if key in DIVIDED:
            assert all(a for i,j,a in out), ("undivided static term",key)
            out = {(i,j,a-1):p for (i,j,a),p in out.items()}
        result[key] = out
    return result
