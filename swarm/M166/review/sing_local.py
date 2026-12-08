"""Referee check of M166 (independent of the lane's code from the text files on): the local structure of Z(kappa) at a
planted point P, in Singular.

The rows are read by Singular itself from swarm/M146/attach/rows/{field,rows_chart}.txt (not through laurent.py / fl.py),
D is Singular's own (the Dx of load.sing, re-typed here), DR1 = Dx(R1), DR2 = Dx(R2).  Laurent variables ti, ci, di are
kept as ring variables with t*ti - 1, c*ci - 1, d*di - 1 (no clearing of denominators).  kappa and P are substituted
by one map that also translates P to the origin.  Output, in a ring with the local ordering ds:
  - the values of the generators at P (must be 0);
  - rank of the Jacobian (10 variables, 9 generators; rank of the lane's 6x7 J = this rank - 3);
  - the Hilbert-Samuel function HS(k) = dim O/(I + m^k), k = 1..KMAX (a curve germ grows linearly, a surface germ
    quadratically; at embedding dimension 2 (rank 5), HS(k) < k(k+1)/2 for one k proves the germ is not 2-dimensional);
  - optionally (CONE=K): the initial forms of degree < K of a standard basis of I + m^K generate T inside the
    tangent-cone ideal in(I); dim V(T) (affine, global ring) bounds dim_P Z from above: 1 is a certificate (mod p,
    at this point) that no component of dimension >= 2 passes through P;
  - optionally (--localdim) dim(std(I)) in ds = the local Krull dimension at P (Mora's algorithm).
Usage: python swarm/M166/review/sing_local.py TRANSCRIPT P_MOD [KMAX] [--localdim]
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, ROOT)
from qslib import singular  # noqa: E402

ROWS = os.path.join(ROOT, "swarm", "M146", "attach", "rows")
CHART = ["t", "c", "d", "a", "u", "v", "e"]
CONST = ["dl", "hF", "hFF", "hFFF", "hFFFF", "omF", "omG", "lFF", "lFG", "lGG", "mFFF", "mFFG", "mFGG", "mGGG"]
BIG = ["t", "ti", "c", "ci", "d", "di", "a", "u", "v", "e", "r2", "r3", "r4", "r5", "r6", "s2", "s3", "s4", "s5", "s6"] + CONST


def read_point(path):
    kap = P = None
    for s in open(path):
        if s.startswith("KAPPA ") and kap is None:
            kap = {kv.split("=")[0]: int(kv.split("=")[1]) for kv in s.split()[1:]}
        elif s.startswith("P ") and P is None:
            P = {kv.split("=")[0]: int(kv.split("=")[1]) for kv in s.split()[1:]}
    return kap, P


def header(p):
    return "\n".join([
        "ring R = %d, (%s), dp; short = 0;" % (p, ",".join(BIG)),
        'execute(read("%s"));' % os.path.join(ROWS, "field.txt"),
        'execute(read("%s"));' % os.path.join(ROWS, "rows_chart.txt"),
        "proc Dx(poly f)",
        "{",
        "  poly Dti = -ti^2*D_t; poly Dci = -ci^2*D_c; poly Ddi = -di^2*D_d;",
        "  return(diff(f,t)*D_t + diff(f,ti)*Dti + diff(f,c)*D_c + diff(f,ci)*Dci + diff(f,d)*D_d + diff(f,di)*Ddi",
        "         + diff(f,a)*D_a + diff(f,u)*D_u + diff(f,v)*D_v + diff(f,e)*D_e);",
        "}",
    ])


def script(kap, P, p, kmax, localdim, control=False, cone=0):
    inv = lambda x: pow(x % p, p - 2, p)
    img = {"t": "t+%d" % P["t"], "ti": "ti+%d" % inv(P["t"]), "c": "c+%d" % P["c"], "ci": "ci+%d" % inv(P["c"]),
           "d": "d+%d" % P["d"], "di": "di+%d" % inv(P["d"]), "a": "a+%d" % P["a"], "u": "u+%d" % P["u"],
           "v": "v+%d" % P["v"], "e": "e+%d" % P["e"]}
    for j in ("r2", "r3", "r4", "r5", "r6", "s2", "s3", "s4", "s5", "s6"):
        img[j] = "0"
    for k in CONST:
        img[k] = str(kap[k] % p)
    last = "Dx(R1_W12)*(1+t)" if control else "Dx(R2_W21)"
    lines = [header(p),
             "poly DR1 = Dx(R1_W12); poly DR2 = %s;" % last,
             "ideal G = R0_Xi, R1_W12, R2_W21, R3_H04, DR1, DR2;",
             "ring S = %d, (t,ti,c,ci,d,di,a,u,v,e), ds; short = 0;" % p,
             "map phi = R, %s;" % ", ".join(img[x] for x in BIG),
             "ideal G = phi(G);",
             "ideal I = G, (t+%d)*(ti+%d)-1, (c+%d)*(ci+%d)-1, (d+%d)*(di+%d)-1;" % (
                 P["t"], inv(P["t"]), P["c"], inv(P["c"]), P["d"], inv(P["d"])),
             singular.emit("at_P", "jet(I, 0)"),
             "matrix JJ = jet(jacob(I), 0);",
             singular.emit("rank10", "rank(JJ)"),
             "list HS; int k;",
             "for (k = 1; k <= %d; k++) { HS = HS + list(vdim(std(jet(I, k-1) + maxideal(k)))); }" % kmax,
             singular.emit("HS", "HS")]
    if cone:
        # in(I) in degrees < K from a standard basis of I + m^K (ds is degree-compatible: lead = lowest degree);
        # T = the ideal of these initial forms is contained in in(I), so dim V(T) >= dim tangent cone = dim_P Z.
        lines += ["ideal SB = std(jet(I, %d) + maxideal(%d));" % (cone - 1, cone),
                  "ideal T; int i; intvec degs;",
                  "for (i = 1; i <= size(SB); i++) { if (deg(lead(SB[i])) < %d) { T = T + jet(SB[i], deg(lead(SB[i])));"
                  " degs = degs, deg(lead(SB[i])); } }" % cone,
                  singular.emit("cone_gen_degrees", "degs"),
                  "ring S2 = %d, (t,ti,c,ci,d,di,a,u,v,e), dp; short = 0;" % p,
                  "ideal T = imap(S, T);",
                  singular.emit("cone_dim_bound", "dim(std(T))"),
                  "setring S;"]
    if localdim:
        lines.append(singular.emit("localdim", "dim(std(I))"))
    return "\n".join(lines) + "\n"


def main():
    path, p = sys.argv[1], int(sys.argv[2])
    kmax = int(sys.argv[3]) if len(sys.argv) > 3 and not sys.argv[3].startswith("-") else 6
    localdim = "--localdim" in sys.argv
    control = "--control" in sys.argv
    cone = int(os.environ.get("CONE", "0"))
    kap, P = read_point(path)
    print("transcript", os.path.relpath(path, ROOT), "p", p, "control" if control else "")
    print("KAPPA", kap)
    print("P", P)
    txt = script(kap, P, p, kmax, localdim, control, cone)
    run = singular.run(txt, timeout=int(os.environ.get("TMO", "1200")), max_rss_gb=float(os.environ.get("MAXGB", "3.5")))
    print(run.summary())
    if not run.ok:
        print("NOT OK:", run.reason)
        sys.exit(3)
    for k in ("at_P", "rank10", "HS", "cone_gen_degrees", "cone_dim_bound", "localdim"):
        if k in run.values:
            print(k, "=", re.sub(r"\s+", " ", str(run.values[k])))


if __name__ == "__main__":
    main()
