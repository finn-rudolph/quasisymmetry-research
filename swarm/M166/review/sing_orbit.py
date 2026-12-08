"""Referee check of M166's all-orbit local tests: the Singular tangent-cone certificate of sing_local.py at a point of
a Galois orbit (coordinates in F_p[th]/phi), with Singular's own algebraic extension (minpoly = phi).
Input: the JSON written by dump_orbits.py.  Usage: python swarm/M166/review/sing_orbit.py ORBITS.json [KMAX]"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sing_local import BIG, CHART, CONST, ROWS, singular  # noqa: E402


def poly_th(cs):
    terms = ["%d*th^%d" % (c, i) for i, c in enumerate(cs) if c]
    return "(" + ("+".join(terms) if terms else "0") + ")"


def script(o, num, p, kmax, cone=5):
    phi = poly_th(o["phi"])
    kap = {k: "(%d)" % (num[k] % p) for k in CONST if k in num}
    for k, cs in o["unk"].items():
        if k in CONST:
            kap[k] = poly_th(cs)
    assert set(kap) == set(CONST), sorted(set(CONST) - set(kap))
    P = dict(zip(CHART, [poly_th(cs) for cs in o["P"]]))
    img = {"t": "t+t0", "ti": "ti+1/t0", "c": "c+c0", "ci": "ci+1/c0", "d": "d+d0", "di": "di+1/d0", "a": "a+a0",
           "u": "u+u0", "v": "v+v0", "e": "e+e0"}
    for j in ("r2", "r3", "r4", "r5", "r6", "s2", "s3", "s4", "s5", "s6"):
        img[j] = "0"
    for k in CONST:
        img[k] = kap[k]
    L = ["ring R = (%d,th), (%s), dp; minpoly = %s; short = 0;" % (p, ",".join(BIG), phi),
         'execute(read("%s"));' % os.path.join(ROWS, "field.txt"),
         'execute(read("%s"));' % os.path.join(ROWS, "rows_chart.txt"),
         "proc Dx(poly f)", "{",
         "  poly Dti = -ti^2*D_t; poly Dci = -ci^2*D_c; poly Ddi = -di^2*D_d;",
         "  return(diff(f,t)*D_t + diff(f,ti)*Dti + diff(f,c)*D_c + diff(f,ci)*Dci + diff(f,d)*D_d + diff(f,di)*Ddi",
         "         + diff(f,a)*D_a + diff(f,u)*D_u + diff(f,v)*D_v + diff(f,e)*D_e);", "}",
         "poly DR1 = Dx(R1_W12); poly DR2 = Dx(R2_W21);",
         "ideal G = R0_Xi, R1_W12, R2_W21, R3_H04, DR1, DR2;",
         "ring S = (%d,th), (t,ti,c,ci,d,di,a,u,v,e), ds; minpoly = %s; short = 0;" % (p, phi)]
    L += ["number %s0 = %s;" % (x, P[x]) for x in ("t", "c", "d", "a", "u", "v", "e")]
    L += ["map phi = R, %s;" % ", ".join(img[x] for x in BIG),
          "ideal G = phi(G);",
          "ideal I = G, (t+t0)*(ti+1/t0)-1, (c+c0)*(ci+1/c0)-1, (d+d0)*(di+1/d0)-1;",
          singular.emit("at_P", "jet(I, 0)"),
          "matrix JJ = jet(jacob(I), 0);",
          singular.emit("rank10", "rank(JJ)"),
          "list HS; int k;",
          "for (k = 1; k <= %d; k++) { HS = HS + list(vdim(std(jet(I, k-1) + maxideal(k)))); }" % kmax,
          singular.emit("HS", "HS"),
          "ideal SB = std(jet(I, %d) + maxideal(%d));" % (cone - 1, cone),
          "ideal T; int i;",
          "for (i = 1; i <= size(SB); i++) { if (deg(lead(SB[i])) < %d) { T = T + jet(SB[i], deg(lead(SB[i]))); } }"
          % cone,
          "ring S2 = (%d,th), (t,ti,c,ci,d,di,a,u,v,e), dp; minpoly = %s; short = 0;" % (p, phi),
          "ideal T = imap(S, T);",
          singular.emit("cone_dim_bound", "dim(std(T))")]
    return "\n".join(L) + "\n"


def main():
    d = json.load(open(sys.argv[1]))
    kmax = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    p = d["p"]
    print("orbits of", d["script"], "seed", d["seed"], "p", p, "num", {k: v for k, v in d["num"].items()})
    for o in d["orbits"]:
        run = singular.run(script(o, d["num"], p, kmax), timeout=int(os.environ.get("TMO", "900")),
                           max_rss_gb=float(os.environ.get("MAXGB", "3.0")))
        head = "ORBIT degree %d (phi %s):" % (o["deg"], o["phi"])
        if not run.ok:
            print(head, "NOT OK:", run.reason, run.summary())
            continue
        vals = {k: re.sub(r"\s+", " ", str(run.values[k])) for k in ("at_P", "rank10", "HS", "cone_dim_bound")}
        print(head, "at_P", vals["at_P"], "| rank10", vals["rank10"], "| HS", vals["HS"], "| cone_dim_bound",
              vals["cone_dim_bound"], "|", run.summary().split(";")[-2].strip())


if __name__ == "__main__":
    main()
