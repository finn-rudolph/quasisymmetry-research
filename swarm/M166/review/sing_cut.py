"""Referee check of M166: one coordinate-pair cut of Z(kappa) in Singular, with the rows read by Singular from the text
files and Singular's own D (as sing_local.py).  The guard is the Laurent form itself: ti, ci, di are variables with
t*ti - 1, c*ci - 1, d*di - 1 (for a cut coordinate among t, c, d its inverse is substituted as a number).
Prints whether the ideal is the unit ideal over F_p.
Usage: python swarm/M166/review/sing_cut.py TRANSCRIPT P_MOD X Y XVAL YVAL"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sing_local import BIG, CONST, ROOT, header, read_point, singular  # noqa: E402

path, p, x, y, xv, yv = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4], int(sys.argv[5]), int(sys.argv[6])
kap, P = read_point(path)
inv = lambda z: pow(z % p, p - 2, p)
cut = {x: xv, y: yv}
keep = [v for v in ("t", "ti", "c", "ci", "d", "di", "a", "u", "v", "e")
        if v not in cut and not (v.endswith("i") and v[0] in cut)]
img = {}
for v in BIG:
    if v in cut:
        img[v] = str(cut[v])
    elif v.endswith("i") and len(v) == 2 and v[0] in cut:
        img[v] = str(inv(cut[v[0]]))
    elif v in keep:
        img[v] = v
    elif v in CONST:
        img[v] = str(kap[v] % p)
    else:
        img[v] = "0"
tor = ["%s*%si-1" % (v, v) for v in ("t", "c", "d") if v not in cut]
txt = "\n".join([header(p),
                 "poly DR1 = Dx(R1_W12); poly DR2 = Dx(R2_W21);",
                 "ideal G = R0_Xi, R1_W12, R2_W21, R3_H04, DR1, DR2;",
                 "ring S = %d, (%s), dp; short = 0;" % (p, ",".join(keep)),
                 "map phi = R, %s;" % ", ".join(img[v] for v in BIG),
                 "ideal I = phi(G), %s;" % ", ".join(tor),
                 "option(redSB);",
                 "ideal SB = std(I);",
                 singular.emit("unit", "(size(SB) == 1) && (deg(SB[1]) == 0)"),
                 singular.emit("dim", "dim(SB)"),
                 singular.emit("vdim", "vdim(SB)")]) + "\n"
print("transcript", os.path.relpath(path, ROOT), "p", p, "cut", cut)
run = singular.run(txt, timeout=int(os.environ.get("TMO", "1500")), max_rss_gb=float(os.environ.get("MAXGB", "3.5")))
print(run.summary())
if not run.ok:
    print("NOT OK:", run.reason)
    sys.exit(3)
print("UNIT" if run.values["unit"].strip() == "1" else "NOT UNIT", "; dim", run.values["dim"].strip(), "; vdim",
      run.values["vdim"].strip())
