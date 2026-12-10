"""M177 probe (not a certificate): the code paths the witnesses do not reach, against independent ground truth.

- 7a with r = 2 (bivariate eliminant, a grid of points), and with a leading U-coefficient identically zero (formal
  degree above the actual one); ground truth: the determinant of Mathlib's Sylvester matrix
  (`Polynomial.sylvester f g m n`: first m columns shifted copies of g, last n columns of f), built here entry by
  entry from Mathlib's definition and computed by sympy over Z[x0, x1].
- 8a with a proper row selection and omitted columns, entries in unselected columns, a checkpoint; ground truth: sympy's
  determinant of the submatrix mod p.
- 8b with a zero top-left entry (pivot search, sign); ground truth: sympy's determinant.
Writes lean/scratch/M177_paths.lean (not in git) with one `example` per case, `= true` or `= false` as the ground
truth says. Run: swarm/sw run M177 swarm/M177/probe/paths_probe.py; swarm/sw lean M177 lake lean scratch/M177_paths.lean
"""
import importlib.util
import random
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location("ced", ROOT / "lean/gen/cert_elim_det.py")
ced = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ced)
rng = random.Random(177)
x0, x1 = sp.symbols("x0 x1")


def rpoly(deg):
    return sum(rng.randint(-9, 9) * x0 ** a * x1 ** b for a in range(deg + 1) for b in range(deg + 1 - a))


def sylvester_det(fc, gc):
    """det of Mathlib's sylvester f g m n with m = len(fc) - 1, n = len(gc) - 1 (coefficients ascending)."""
    m, n = len(fc) - 1, len(gc) - 1
    N = m + n
    A = sp.zeros(N, N)
    for i in range(N):
        for j in range(N):
            if j < m:
                j1 = j
                A[i, j] = gc[i - j1] if j1 <= i <= j1 + n else 0
            else:
                j1 = j - m
                A[i, j] = fc[i - j1] if j1 <= i <= j1 + m else 0
    return sp.expand(A.det(method="berkowitz"))


def cpoly2(e):
    P = sp.Poly(sp.expand(e), x0, x1)
    return sorted([(int(c), a + 256 * b) for (a, b), c in P.terms() if c != 0], key=lambda t: t[1])


def elim2(e):
    P = sp.Poly(sp.expand(e), x0, x1)
    return [(int(c), [a, b]) for (a, b), c in P.terms() if c != 0]


L = ["module", "", "import QS.Defs.CertElim", "import QS.Defs.CertMinor", "", "open QS.Cert", "",
     "noncomputable section", ""]
checks = []


def rescert(name, c):
    fl = ", ".join(ced.cpoly(q) for q in c["f"])
    gl = ", ".join(ced.cpoly(q) for q in c["g"])
    el = ", ".join(f"({ced.zlit(cc)}, [{', '.join(ced.nlit(x) for x in e)}])" for cc, e in c["elim"])
    return (f"def {name} : ResCert where\n  r := {c['r']}\n  f := [{fl}]\n  g := [{gl}]\n"
            f"  content := {ced.zlit(c['content'])}\n  elim := [{el}]\n  K := {c['K']}\n")


# ---- 7a, r = 2
for case, zero_top in (("biv", False), ("bivFormal", True)):
    fc = [rpoly(2) for _ in range(3)]
    gc = [rpoly(2) for _ in range(3)]
    if zero_top:
        fc[-1] = 0
    truth = sylvester_det(fc, gc)
    if not zero_top:
        U = sp.Symbol("U")
        F = sum(c * U ** i for i, c in enumerate(fc))
        G = sum(c * U ** i for i, c in enumerate(gc))
        assert sp.expand(sp.resultant(F, G, U) - truth) == 0, "sympy's resultant differs from Mathlib's Sylvester"
    cert = dict(r=2, f=[cpoly2(c) for c in fc], g=[cpoly2(c) for c in gc], content=1, elim=elim2(truth), K=0)
    cert["K"] = ced.choose_K(cert)
    pts = ced.grid(ced.res_bounds(cert))
    assert ced.res_passes(cert)
    ctl = dict(cert, elim=[(cert["elim"][0][0] + 1, cert["elim"][0][1])] + cert["elim"][1:])
    assert not ced.res_passes(ctl)
    L.append(rescert(case, cert))
    L.append(rescert(case + "Ctl", ctl))
    checks.append(f"example : (resHead {case} && (resPoints {case}).all (resAt {case})) = true := by decide +kernel")
    checks.append(f"example : (resHead {case}Ctl && (resPoints {case}Ctl).all (resAt {case}Ctl)) = false := by decide +kernel")
    checks.append(f"example : (resPoints {case}).length = {len(pts)} := by decide +kernel")
    print(case, "bounds", ced.res_bounds(cert), "points", len(pts), "K", cert["K"], "eliminant terms", len(cert["elim"]))

# ---- 8a, selections
p = 65521
for case, singular in (("sel", False), ("selSing", True)):
    nr, nc = 7, 6
    A = [[rng.choice([0, 0, rng.randint(-10 ** 6, 10 ** 6)]) for _ in range(nc)] for _ in range(nr)]
    rowSel, omitCols = [0, 2, 3, 5], [0, 3]
    colSel = [j for j in range(nc) if j not in omitCols]
    for i in rowSel:
        for j in colSel:
            if A[i][j] == 0:
                A[i][j] = rng.randint(1, 50)
    if singular:
        for j in colSel:
            A[3][j] = A[0][j] + p * rng.randint(-3, 3)
    sub = sp.Matrix([[A[i][j] for j in colSel] for i in rowSel])
    nonsing = sub.det() % p != 0
    assert nonsing != singular
    rows = [[(j, A[i][j]) for j in range(nc) if A[i][j]] for i in range(nr)]
    c = dict(p=p, ncols=nc, rows=rows, rowSel=rowSel, omitCols=omitCols, cps=[])
    if not singular:
        cp = ced.run_steps(p, 4, 2, 4, ced.pack_minor(c))
        c["cps"] = [(2, cp)]
    assert ced.minor_head(c) and ced.minor_passes(c) == nonsing
    rl = "[" + ", ".join("[" + ", ".join(f"({j}, {ced.zlit(v)})" for j, v in r) + "]" for r in rows) + "]"
    cps = "[" + ", ".join(f"({s}, [{', '.join(ced.nlit(x) for x in l)}])" for s, l in c["cps"]) + "]"
    L.append(f"def {case} : MinorCert where\n  p := {p}\n  ncols := {nc}\n  rows := {rl}\n  rowSel := {rowSel}\n"
             f"  omitCols := {omitCols}\n  cps := {cps}\n")
    want = "true" if nonsing else "false"
    segs = " && ".join(f"minorSeg {case} {k}" for k in range(len(c["cps"]) + 1))
    checks.append(f"example : (minorHead {case} && {segs}) = {want} := by decide +kernel")
    print(case, "det mod p", sub.det() % p, "expected", want)

# ---- 8b, pivot search
mat = [[0, 3, -2, 5], [4, 1, 0, -1], [2, -7, 3, 3], [-1, 2, 2, 0]]
d = int(sp.Matrix(mat).det())
for case, dd in (("piv", d), ("pivCtl", d + 1)):
    c = dict(K=31, mat=mat, det=dd)
    assert ced.det_check(c) == (dd == d)
    m_ = "[" + ", ".join(ced.zlist(r) for r in mat) + "]"
    L.append(f"def {case} : DetCert where\n  K := 31\n  mat := {m_}\n  det := {ced.zlit(dd)}\n")
    checks.append(f"example : detCheck {case} = {'true' if dd == d else 'false'} := by decide +kernel")
print("det", d)

L.append("end\n")
L += checks
path = ROOT / "lean/scratch/M177_paths.lean"
path.write_text("\n".join(L) + "\n")
print("wrote", path.name, len(checks), "kernel checks")
