"""M328 referee. Size of a Nullstellensatz certificate over F_p(g) for the lane's five jet-chart curves.

At degree D (default 7, the smallest D with 1 in the Macaulay span at generic g, macaulay.py), take the Macaulay matrix
A(g) (rows = monomial multiples m*f_i, columns = monomials in mu,b,J of degree <= D).  At a random g fix a maximal set S
of independent rows and the pivot columns C of A_S.  Then the certificate 1 = sum_{s in S} x_s(g) (m_s f_{i_s}) is
unique on S, x(g) = rational functions of g, computed by evaluation at many g and rational reconstruction mod p.
Reports deg det A_{S,C}(g) and the common denominator / numerator degrees of x: a certificate
  d(g) = sum_s (d x_s)(g) * m_s * f_{i_s}  with  d x_s in F_p[g]
has these degrees.  Over Q the degrees are the same at a good prime; the digits are not measured.
usage: certdeg.py bJ_pickle labels p [D] [npts]"""
import sys, pickle, itertools, random, time
from flint import nmod_mat, nmod_poly
d = pickle.load(open(sys.argv[1], "rb")); labs = sys.argv[2].split(","); P = int(sys.argv[3])
D = int(sys.argv[4]) if len(sys.argv) > 4 else 7
NPTS = int(sys.argv[5]) if len(sys.argv) > 5 else 6000
names = d["vars"]
curves = []
for lab, qd in d["res"]:
    if lab not in labs:
        continue
    co = {}
    for m, (c1, c2) in qd.items():
        e = dict(zip(names, m))
        key = (e["mu"], e["b"], e["J"])
        co.setdefault(key, {})[e["g"]] = (co.get(key, {}).get(e["g"], 0) + c1 * pow(c2, -1, P)) % P
    cop = {k: nmod_poly([v.get(i, 0) for i in range(max(v) + 1)], P) for k, v in co.items()}
    curves.append((lab, cop))
monos = [k for k in itertools.product(range(D + 1), repeat=3) if sum(k) <= D]
idx = {k: i for i, k in enumerate(monos)}
rowspec = []
for ci, (lab, f) in enumerate(curves):
    df = max(sum(k) for k in f)
    for m in monos:
        if sum(m) + df <= D:
            rowspec.append((ci, m))
print(f"D={D}: {len(rowspec)} rows x {len(monos)} columns; g-degrees of the curves:",
      {lab: max(p.degree() for p in f.values()) for lab, f in curves}, flush=True)


def build(g0, rows=None, cols=None):
    rows = rows if rows is not None else range(len(rowspec))
    cols = cols if cols is not None else list(range(len(monos)))
    cpos = {c: j for j, c in enumerate(cols)}
    vals = [{k: int(p(g0)) for k, p in f.items()} for _, f in curves]
    M = nmod_mat(len(rows), len(cols), P)
    for i, r in enumerate(rows):
        ci, m = rowspec[r]
        for k, v in vals[ci].items():
            j = cpos.get(idx[tuple(x + y for x, y in zip(k, m))])
            if j is not None and v:
                M[i, j] = v
    return M


rnd = random.Random(5)
gr = rnd.randrange(2, P)
A = build(gr)
At = A.transpose()
R_, rk = At.rref()
S = []
for i in range(rk):  # pivot columns of rref(A^T) = independent rows of A
    for j in range(At.ncols()):
        if int(R_[i, j]):
            S.append(j); break
AS = build(gr, S)
R2, rk2 = AS.rref()
C = []
for i in range(rk2):
    for j in range(AS.ncols()):
        if int(R2[i, j]):
            C.append(j); break
const = idx[(0, 0, 0)]
print(f"rank {rk}; |S| = {len(S)}, |C| = {len(C)}, constant column in C: {const in C}", flush=True)
print("rows of S per curve:", {curves[ci][0]: sum(1 for s in S if rowspec[s][0] == ci) for ci in range(len(curves))})
e = nmod_mat(len(C), 1, [1 if c == const else 0 for c in C], P)
gdeg = [max(p.degree() for p in f.values()) for _, f in curves]
bound = sum(gdeg[rowspec[s_][0]] for s_ in S)
npts = bound + 12
print("degree bound for det and adjugate entries:", bound, "; evaluation points:", npts, flush=True)
import numpy as np
pts = np.arange(1, npts + 1, dtype=np.int64)
dets, ys = [], []
t0 = time.time()
for g_ in pts:
    M = build(int(g_), S, C)
    dt = int(M.det())
    if dt:
        x = M.transpose().solve(e)
        ys.append([int(x[i, 0]) * dt % P for i in range(len(S))])
    else:   # adjugate via a perturbation is not needed: record zeros only for det, skip y (rare)
        raise SystemExit("det vanishes at an evaluation point; choose other points")
    dets.append(dt)
print(f"{npts} evaluations {time.time()-t0:.1f}s", flush=True)
INV = np.array([0] + [pow(i, -1, P) for i in range(1, P)], dtype=np.int64)


def interp(yv):
    """Newton interpolation at the points 1..n (spacing 1), mod P."""
    c = np.array(yv, dtype=np.int64) % P
    n = len(c)
    for j in range(1, n):
        c[j:] = (c[j:] - c[j - 1:-1]) % P * INV[j] % P
    X = nmod_poly([0, 1], P)
    poly = nmod_poly([int(c[-1])], P)
    for i in range(n - 2, -1, -1):
        poly = poly * (X - int(pts[i])) + int(c[i])
    return poly


detp = interp(dets)
print("deg det A_{S,C}(g) =", detp.degree(), flush=True)
g_all = detp
ymax = 0
for i in range(len(S)):
    yi = interp([yy[i] for yy in ys])
    ymax = max(ymax, yi.degree())
    g_all = g_all.gcd(yi)
print("max degree of the adjugate entries y_s = det * x_s:", ymax)
print("gcd(det, all y_s): degree", g_all.degree())
print("reduced certificate: d(g) = sum c_s(g) m_s f_s with deg d =", detp.degree() - g_all.degree(),
      "and max deg c_s =", ymax - g_all.degree())
dd = detp // g_all
print("factor degrees of d(g):", sorted((f.degree(), m) for f, m in dd.factor()[1]))
print("total %.1fs" % (time.time() - t0))
