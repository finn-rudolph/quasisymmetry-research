"""M164 referee: own check of (G) by a different method (Groebner basis over Q(r), Singular) on rows from an independent
exporter: the X84 referee's own engine (swarm/X84/review/eng.py -> own_infinity.py -> scratch/limits.pkl).

(G): over an algebraic closure of C(r), V(H30, W30, W31, H41) = the two points of the conic (1).
Usage: own_G.py MODE     MODE in {p, q, q7, qb}: p = F_32003(r) (timing probe), q = Q(r) for {H30,W30,W31,H41},
q7 = Q(r) for M160's seven rows (no H40), qb = the four rows by a block order (dp(3),dp(1)) over Q[r] first, the
result passed to Q(r) (a Groebner basis of I Q[r][u,v,z] for the block order is one of I Q(r)[u,v,z] for dp).  Exit 3 when Singular gives no answer."""
import pickle, sys, time
from pathlib import Path
import sympy as sp
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[3]))  # the repository root
from qslib import singular

ROOT = Path(__file__).resolve().parents[3]  # the repository root
r, u, v, z = sp.symbols("r u v z")
lim = pickle.loads((ROOT / "swarm/X84/review/scratch/limits.pkl").read_bytes())


def clear(expr):
    """numerator, with all powers of r-1, r+1 and the rational content removed (as X84's guard clearing)"""
    num = sp.numer(sp.together(sp.sympify(expr)))
    f = sp.Poly(num, r, u, v, z)
    for fac in (r - 1, r + 1):
        g = sp.Poly(fac, r, u, v, z)
        while True:
            q, rem = sp.div(f, g)
            if not rem.is_zero:
                break
            f = q
    return f.primitive()[1]


mode = sys.argv[1]
keys = ("H30", "W30", "W31", "H41") if mode in ("p", "q", "qb") else ("H30", "W30", "W31", "H41", "H42", "H43", "H44")
t0 = time.time()
rows = {k: clear(lim[k]) for k in keys}
print("rows from the X84 referee's engine; total degrees", {k: p.total_degree() for k, p in rows.items()}, flush=True)

# link to the lane's rows: equal up to a nonzero rational constant
lane = dict(l.split(" ", 1) for l in (ROOT / "swarm/M164/brief/census8.txt").read_text().splitlines())
for k, p in rows.items():
    L = sp.Poly(sp.sympify(lane[k].replace("^", "**"), locals={"r": r, "u": u, "v": v, "z": z}), r, u, v, z)
    ratio = sp.cancel(p.as_expr() / L.as_expr())
    print("ratio own/census8", k, ratio, flush=True)

char = "32003" if mode == "p" else "0"
polys = ",\n".join(str(p.as_expr()).replace("**", "^") for p in rows.values())
if mode == "qb":
    body = "ring B=0,(u,v,z,r),(dp(3),dp(1)); short=0; option(noredSB);\nideal I0=" + polys + ";\n"
    prog = "/tmp/claude-1000/s/846515430040/scratchpad/own_G_progress.txt"
    body += "int tb=timer; ideal G0=std(I0); int tb1=timer;\n" + singular.emit("block_seconds", "tb1-tb")
    body += 'write(":w %s", "block std done, seconds " + string(tb1-tb) + ", size " + string(size(G0)));\n' % prog
    body += singular.emit("block_size", "size(G0)")
    body += "ring R=(0,r),(u,v,z),dp; short=0; option(redSB); ideal I=imap(B,I0); ideal GB0=imap(B,G0);\n"
    body += "ideal C=u-r*v, z-(4*r^2+2)*v+2*r*(r^2+1), v^2-4*r*v+2*(r^2+1); ideal SC=std(C);\n"
    body += "int t0=timer; ideal G=std(GB0); int t1=timer;\n"
    body += singular.emit("I_in_G", "size(reduce(I,G))==0")
else:
    body = "ring R=(%s,r),(u,v,z),dp; short=0; option(redSB);\n" % char
    body += "ideal I=" + polys + ";\n"
    body += "ideal C=u-r*v, z-(4*r^2+2)*v+2*r*(r^2+1), v^2-4*r*v+2*(r^2+1); ideal SC=std(C);\n"
    body += "int t0=timer; ideal G=std(I); int t1=timer;\n"
body += singular.emit("basis_size", "size(G)") + singular.emit("vdim", "vdim(G)")
body += singular.emit("conic_in_I", "size(reduce(C,G))==0")
body += singular.emit("I_in_conic", "size(reduce(I,SC))==0")
body += singular.emit("G_in_conic", "size(reduce(G,SC))==0")
body += singular.emit("std_seconds", "t1-t0")
body += "print(G);\n"
out = singular.run(body, timeout=1500, max_rss_gb=1.8)
print(out.summary(), flush=True)
if not out.ok:
    print(out.error_lines[:6]); print("NO ANSWER (run not ok)"); raise SystemExit(3)
vals = out.values
for k, val in vals.items():
    print(k, val)
print("reduced basis:")
print("\n".join(l for l in out.output.splitlines() if l.startswith("G[") or l.startswith("_[")))
ok = vals.get("I_in_G", "1") == "1" and vals["vdim"] == "2" and vals["conic_in_I"] == "1" and vals["I_in_conic"] == "1" and vals["G_in_conic"] == "1"
print("seconds", round(time.time() - t0, 1))
print("RESULT: ideal of", "+".join(keys), "over", "F_32003(r)" if mode == "p" else "Q(r)" + (" (via block order)" if mode == "qb" else ""),
      "EQUALS the conic ideal (1)" if ok else "does NOT equal the conic ideal")
