"""Cross-check the uneliminated input and the polar field on full jet rings."""
import sys
from pathlib import Path

sys.path.append(str(Path("swarm/X151").resolve()))
from speed import raw
from polar import derive
from rounds.R22.strategy.review.rows import Disk


def disk_rows():
    # In the disk recurrence x,y are the disk's Cartesian coordinates.
    orders = range(9)
    r = Disk("tilt " + " ".join(f"{s}{i}" for s in "PT" for i in orders))
    p, T, X, I = r.get("P0 T0 tilt I2")
    r.sigma = -r.h*X
    r.tau = T+I-r.n*r.L**2
    r.d.update(k=r.k*(p-X), L=r.L*(X-p),
               tilt=X**2+r.n**2*(1-r.L**4)+2*r.n*T*r.L**2)
    for s in "PT":
        for i in range(8):
            r.d[f"{s}{i}"] = r.g[f"{s}{i+1}"]
        r.block.append(f"{s}8")
    return r, r.compute(4)


def compare_raw():
    a, F = raw(4)
    r, rows = disk_rows()
    mp = {**a.g, "tilt": a.g["x"], "L": a.ki, "n": a.nu, "h": a.ni}
    assert set(rows) == {"Q2","C32","Q3","C42","C43","Q4"}
    for name, row in rows.items():
        assert all(v <= 0 or (k in mp and k not in ("x", "y"))
                   for k, v in zip(r.names, row.degrees()))
        out = row.compose(*(mp.get(k, a.zero) for k in r.names))
        assert a.red(out-F[name]) == a.zero, name
        print("Q5 and X87 arclength rows agree", name, len(out), flush=True)
    return a, F


def compare_polar(a, F):
    r, field = derive()
    for k in ("A","B","R"):
        assert all(v <= 0 or s not in {"u1","b2","b3","b4","b5","b6"}
                   for s,v in zip(r.names,field[k].degrees()))
    # This time substitute into the original equations without subtracting
    # any lower derivatives. Use the solved rational derivation throughout.
    mp = dict(r.g)
    for s, name in [("P","p"), ("T","T")]:
        h = r.g[name]
        high = max(F[k].degrees()[a.idx[f"{s}0"]] for k in ("Q2","C32","Q3"))
        assert high > 0
        last = max(i for i in range(13)
                   if any(F[k].degrees()[a.idx[f"{s}{i}"]]>0
                          for k in ("Q2","C32","Q3")))
        for i in range(last+1):
            mp[f"{s}{i}"] = h
            if i < last:
                h = r.D(h)
    for name in ("Q2","C32","Q3"):
        assert all(v <= 0 or k in mp for k, v in zip(a.names, F[name].degrees()))
        pull = F[name].compose(*(mp.get(k, r.zero) for k in a.names))
        target = field["R"] if name=="Q3" else r.zero
        assert not r.red(pull-target), name
        print("raw polar substitution", name, "PASS", flush=True)


if __name__ == "__main__":
    compare_polar(*compare_raw())
    print("INPUT ROW CHECKS PASS", flush=True)
