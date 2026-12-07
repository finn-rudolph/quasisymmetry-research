"""M152 referee: recompute the decisive closing steps of cert/curve_ii_full.json in Singular (another engine),
from the equation sets that check.py holds at those steps (probe_checker.py dumps).  Writes one Singular script per
branch, runs it with qslib.singular.run (fail closed) and prints the values.
Usage: python closing_singular.py PROBE_DIR WORKDIR [branch ...]   branches: x0zero w0zero qzero qnonzero modp
"""
import json, sys, time
from pathlib import Path
from qslib import singular

probe, work = Path(sys.argv[1]), Path(sys.argv[2])
work.mkdir(parents=True, exist_ok=True)
want = sys.argv[3:] or ["x0zero", "w0zero", "qzero", "qnonzero", "modp"]


def state(label, op, name=None):
    for f in sorted(probe.glob("state_*.json")):
        d = json.loads(f.read_text())
        if d["label"] == label and d["step"]["op"] == op and (name is None or d["step"].get("name") == name):
            return d
    raise SystemExit(f"no state {label} {op} {name}")


def header(d, char=0):
    return f"ring R = {char}, ({','.join(d['vars'])}), dp;\noption(redSB);\n"


def polys(d, keys):
    return "".join(f"poly {k.replace(':', '_').replace('[', '_').replace(']', '_').replace('-', 'm')} = {d['eqs'][k]};\n"
                   for k in keys)


def nm(k):
    return k.replace(':', '_').replace('[', '_').replace(']', '_').replace('-', 'm')


# a helper: strip all factors W0 (W0 != 0 on the branch); univariate checks
HELP = r"""
proc stripvar(poly f, poly x)
{
  // divide f by the largest power of the variable x that divides it
  while ((f != 0) && (subst(f, x, 0) == 0)) { f = f / x; }
  return(f);
}
proc nvarsin(poly f)
{
  int i, n; for (i = 1; i <= nvars(basering); i++) { if (deg(f, onevec(i)) > 0) { n++; } } return(n);
}
proc onevec(int i) { intvec w = 0:nvars(basering); w[i] = 1; return(w); }
"""
scripts = {}

if "x0zero" in want:
    d = state("root/x0=0", "unit")
    s = header(d) + HELP
    gens = []
    s += "poly acc = 0;\n"
    for k, c in d["cofactors"].items():
        if k.startswith("nonzero:"):
            h, iv = d["nonzero"][k[8:]]
            g = f"({h})*{iv} - 1"
        else:
            g = d["eqs"][k]
        s += f"acc = acc + ({c})*({g});\n"
    s += singular.emit("x0zero_identity", "acc") + "\n"
    s += f'poly ecount = {len(d["eqs"])};\n'
    scripts["x0zero"] = s

if "w0zero" in want:
    d3 = state("root/x0=1/W0=0", "resultant", "r0")
    d4 = state("root/x0=1/W0=0", "resultant", "Y45")
    s = header(d3) + HELP + polys(d3, ["R1_W12[-1]", "X23"]) + polys(d4, ["X45", "R1_W12[0]"])
    s += """
poly r0 = resultant(R1_W12_m1_, X23, omG);
poly Y45 = resultant(X45, R1_W12_0_, dl);
poly r1 = resultant(R1_W12_m1_, Y45, omG);
poly g = gcd(r0, r1);
string info = "r0 vars " + string(nvarsin(r0)) + " deg_omF " + string(deg(r0, onevec(rvar(omF)))) +
              "; r1 vars " + string(nvarsin(r1)) + " deg_omF " + string(deg(r1, onevec(rvar(omF)))) +
              "; Y45 deg_dl " + string(deg(Y45, onevec(rvar(dl))));
"""
    s += singular.emit("w0zero_info", "info") + "\n" + singular.emit("w0zero_gcd", "g") + "\n"
    scripts["w0zero"] = s

if "qzero" in want or "qnonzero" in want:
    d8 = state("root/x0=1/W0!=0", "resultant", "RVY3P")
    base = header(d8) + HELP + polys(d8, ["M:R1_W12[0]", "Y3P", "Y34", "Y45", "Y35"]) + """
poly F2 = M_R1_W12_0_;
poly q = 160*U^2 - 1262*U + 2491;
"""
    if "qzero" in want:
        s = base + """
ideal Q = std(q);
poly F2z = reduce(F2, Q);
list Ys = reduce(Y3P, Q), reduce(Y34, Q), reduce(Y45, Q);
list RU; int k; poly r; string info;
for (k = 1; k <= 3; k++)
{
  r = resultant(F2z, Ys[k], V);
  r = resultant(q, r, U);
  r = stripvar(r, W0);
  RU[k] = r;
  info = info + " RU" + string(k) + ": vars " + string(nvarsin(r)) + " deg_W0 " + string(deg(r, onevec(rvar(W0))));
}
poly g = gcd(gcd(RU[1], RU[2]), RU[3]);
"""
        s += singular.emit("qzero_info", "info") + "\n" + singular.emit("qzero_gcd", "g") + "\n"
        scripts["qzero"] = s
    if "qnonzero" in want:
        s = base + """
int tt = timer;
list RV; list Yl = Y3P, Y34, Y45; int k; poly r; string info; int m;
for (k = 1; k <= 3; k++)
{
  r = resultant(F2, Yl[k], V);
  r = stripvar(r, W0);
  m = 0;
  while (reduce(r, std(q)) == 0) { r = r / q; m++; }   // exact division by q while q divides
  RV[k] = r;
  info = info + " RV" + string(k) + ": q^" + string(m) + " removed, deg_U " + string(deg(r, onevec(rvar(U)))) +
         " deg_W0 " + string(deg(r, onevec(rvar(W0)))) + " (" + string(timer - tt) + " s)";
}
poly A1 = stripvar(resultant(RV[1], RV[2], U), W0);
info = info + " | Res_U(RV3P,RV34): vars " + string(nvarsin(A1)) + " deg_W0 " + string(deg(A1, onevec(rvar(W0)))) + " (" + string(timer - tt) + " s)";
poly A2 = stripvar(resultant(RV[1], RV[3], U), W0);
info = info + " | Res_U(RV3P,RV45): vars " + string(nvarsin(A2)) + " deg_W0 " + string(deg(A2, onevec(rvar(W0)))) + " (" + string(timer - tt) + " s)";
poly g = gcd(A1, A2);
"""
        s += singular.emit("qnonzero_info", "info") + "\n" + singular.emit("qnonzero_gcd", "g") + "\n"
        scripts["qnonzero"] = s

if "modp" in want:
    # the whole branch x0 = 1 after the certificate's pivots (58 equations), with dl != 0 and W0 not split,
    # and the final W0 != 0 system: unit ideal modulo two primes (corroboration by Groebner bases, not exact)
    d2 = state("root/x0=1", "split")
    d8 = state("root/x0=1/W0!=0", "resultant", "RVY3P")
    for pr in (32003, 2147483647 % 1000003 or 1000003):
        pass
    s = ""
    for pr in (32003, 65521):
        s += header(d2, pr).replace("ring R", f"ring R{pr}") + f"ideal I{pr} = " + ",\n".join(
            f"{v}" for v in d2["eqs"].values()) + f", dl*idl - 1;\n"
        s += f"ideal G{pr} = std(I{pr});\n" + singular.emit(f"x0one_all_mod{pr}", f"G{pr}") + "\n"
        s += header(d8, pr).replace("ring R", f"ring S{pr}") + f"ideal J{pr} = " + ",\n".join(
            d8["eqs"][k] for k in ["M:R1_W12[0]", "Y34", "Y35", "Y3P", "Y45"]) + ", W0*iW0 - 1;\n"
        s += f"ideal H{pr} = std(J{pr});\n" + singular.emit(f"w0nonzero_final_mod{pr}", f"H{pr}") + "\n"
    scripts["modp"] = s

for name, s in scripts.items():
    (work / f"closing_{name}.sing").write_text(s)
    t0 = time.time()
    r = singular.run(s, timeout=3000, max_rss_gb=3, log_path=str(work / f"closing_{name}.log"))
    print(f"== {name}: ok={r.ok} {time.time()-t0:.0f} s", flush=True)
    if not r.ok:
        print("   ", getattr(r, "reason", ""), str(getattr(r, "stdout", ""))[-500:])
    for k, v in r.values.items():
        print(f"   {k}: {v[:600]}")
