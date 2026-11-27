# Last updated 2026-11-27 16:08 by the referee of X51 (Claude Opus 5.5)
"""Second engine for X51's A residue systems: Singular std over F_65521 with a Rabinowitsch guard, on the whole
(h, s) plane or on a line (h, s) = (h0 + h1 t, s0 + s1 t). Uses the lane's build() (X48's footprints) for the
polynomials only; the Groebner computation and the reading are Singular's (qslib.singular.run, fail-closed)."""
import argparse, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import a_residue as A
from qslib import singular

ap = argparse.ArgumentParser()
ap.add_argument("which", choices=["A1", "A2"])
ap.add_argument("case", choices=["all", "w2", "P"])
ap.add_argument("--line", type=int, nargs=4)
ap.add_argument("--timeout", type=int, default=900)
a = ap.parse_args()
ring, fs, w2, z, pole = A.build(a.which)
h, s = (ring.v[n] for n in A.BASE)
target = {"all": ring.one, "w2": w2, "P": pole}[a.case]
guard = h*s*target*(z if a.which == "A1" else ring.one)
names = list(ring.ctx.names())
if a.line:
    h0, h1, s0, s1 = a.line
    # reuse the variable 'ph' as the line parameter t
    t = ring.v[A.BASE[0]]
    imgs = list(ring.ctx.gens())
    imgs[names.index(A.BASE[0])] = h0 + h1*t
    imgs[names.index(A.BASE[1])] = s0 + s1*t + 0*t
    fs = [f.compose(*imgs) for f in fs]
    guard = guard.compose(*imgs)
used = [n for i, n in enumerate(names) if any(f and f.degrees()[i] > 0 for f in fs + [guard])]
def sing(f):
    return "+".join("*".join([str(c)] + [n + ("^" + str(k) if k != 1 else "") for n, k in zip(names, e) if k])
                    for e, c in f.to_dict().items()) or "0"
script = f"ring cc={A.P},({','.join(used)},Inv),dp;\n"
script += "ideal aa=" + ",\n".join([*(sing(f) for f in fs if f), f"Inv*({sing(guard)})-1"]) + ";\n"
script += "option(redSB); ideal bb=std(aa);\n"
script += singular.emit("size", "size(bb)") + singular.emit("one_in", "reduce(1,bb)==0") + singular.emit("dim", "dim(bb)")
print(a.which, a.case, "line" if a.line else "plane", a.line or "", "variables", used, "rows", len(fs), flush=True)
r = singular.run(script, timeout=a.timeout, max_rss_gb=2.5)
print("ok", r.ok, r.reason, "values", r.values, "elapsed", getattr(r, "elapsed", None), flush=True)
if not r.ok:
    sys.exit(3)
