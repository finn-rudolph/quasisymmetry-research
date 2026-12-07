"""Referee's own second-order test at the six quadrupole-free helices of M149 Proposition 9 (result.md Sec. 4 claims,
in floating point, that the second-order equations are inconsistent there).

Ansatz (real data): t = mu + eps t1 + eps^2 t2, q = eps q1 + eps^2 q2 with the periodic mode
  t1 = T e^{i nu s} + c.c.,  q1 = Q e^{i nu s} + conj(Qb) e^{-i nu s}   (qb1 = conj(q1)),
  t2 = T0 + T2 e^{2 i nu s} + c.c.,  q2 = k0 + Q2 e^{2 i nu s} + B2 e^{-2 i nu s}   (9 real unknowns).
The eps^2 coefficient of item 1 and of each q-form row, at the harmonics 0 and +-2, is affine in the 9 unknowns
(first harmonic: frequency shift and a first-harmonic part of w2, not needed). Computed EXACTLY in harmonics (no
sampling): eps^2-coefficient = grad R . v2 + (1/2) v1^T Hess R v1 at the helix, with v the 17 variables
(t, ti, a, q0..q6, qb0..qb6) expanded by series arithmetic from the definitions. mpmath, 40 digits.
Run: swarm/sw run M149 swarm/M149/review/p9_order2.py
"""
import re, os, time
import sympy as sp
import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
ROWS = os.path.join(HERE, "..", "attach", "rows", "rows_q.txt")
T0clock = time.time()
mp.mp.dps = 40
names_q = [f"q{j}" for j in range(7)]; names_qb = [f"qb{j}" for j in range(7)]
consts = "dl hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
S = {n: sp.Symbol(n) for n in ["t", "ti", "a"] + names_q + names_qb + consts}
VARS = [S[n] for n in ["t", "ti", "a"] + names_q + names_qb]
jets = [S[n] for n in names_q + names_qb]
mu = sp.Symbol("mu")
order = ["C3", "W11", "R0_Xi", "R1_W12", "R2_W21", "R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40"]
rows = {}
for line in open(ROWS):
    m = re.match(r"poly (\w+) = (.*);\s*$", line)
    if m:
        rows[m.group(1)] = m.group(2)

def trunc2(text):
    terms = re.findall(r"[+-]?[^+-]+", text.replace("^", "**"))
    keep = []
    for tm in terms:
        e = sp.sympify(tm, locals=S)
        d = sum(sp.degree(e, j) for j in jets if e.has(j))
        if d <= 2:
            keep.append(e)
    return sp.Add(*keep)

I = sp.I
w, L, m = S["omF"], S["lGG"], S["mFGG"]
base = {S["t"]: mu, S["ti"]: 1/mu, S["a"]: I*mu, S["dl"]: -2*I, S["hF"]: -mu**2,
        S["omG"]: 0, S["lFG"]: 0, S["mFFG"]: 0, S["mGGG"]: 0}
base.update({j: 0 for j in jets})
sol = {S["hFF"]: -(1 + w)*mu**2,
       S["lFF"]: -(w**2 + L*mu**2 - mu**3/2 - 6*w + 12),
       S["hFFF"]: 2*L*mu**4 - mu**5/2 + (3*w**2 - 31*w + 66)*mu**2,
       S["mFFF"]: 2*w**3 - (4*mu**3 + 18)*w**2 + (51*mu**3 + 108)*w/2 + mu**2*L - mu**2*m - (73*mu**3 + 96)/2}
sol[S["hFFFF"]] = (36*mu**5*w**2 - 296*mu**5*w - mu**4*w*L + sp.Rational(1205, 2)*mu**5 + 26*mu**4*L + 3*mu**4*m
                   - 4*mu**2*w**2 + 26*mu**2*w - 42*mu**2)          # verified in p9_linear.txt
args = (mu, w, L, m)
GH = {}
for k in order:
    P = trunc2(rows[k])
    P = P.subs({S["hFFFF"]: sol[S["hFFFF"]]}).subs(sol)
    g = [sp.lambdify(args, sp.expand(sp.diff(P, x).subs(base)), "mpmath") for x in VARS]
    H = [[sp.lambdify(args, sp.expand(sp.diff(P, x, y).subs(base)), "mpmath") if j >= i else None
          for j, y in enumerate(VARS)] for i, x in enumerate(VARS)]
    c0 = sp.lambdify(args, sp.expand(P.subs(base)), "mpmath")
    GH[k] = (c0, g, H)
print(f"gradients and Hessians at the helix: {time.time()-T0clock:.1f} s")

# ---- series arithmetic: a series is [dict0, dict1, dict2] (orders in eps), dict: harmonic -> mpc
def S0(c): return [{0: mp.mpc(c)}, {}, {}]
def add(*xs):
    out = [{}, {}, {}]
    for x in xs:
        for o in range(3):
            for h, c in x[o].items():
                out[o][h] = out[o].get(h, 0) + c
    return out
def scal(c, x): return [{h: c*v for h, v in d.items()} for d in x]
def mul(x, y):
    out = [{}, {}, {}]
    for o1 in range(3):
        for o2 in range(3 - o1):
            for h1, c1 in x[o1].items():
                for h2, c2 in y[o2].items():
                    out[o1+o2][h1+h2] = out[o1+o2].get(h1+h2, 0) + c1*c2
    return out
def der(x, nu): return [{h: 1j*h*nu*c for h, c in d.items()} for d in x]
def conjd(d): return {-h: mp.conj(c) for h, c in d.items()}

def run(point):
    muv, nuv, wv, Lv, mv = [mp.mpf(z) for z in point]
    dl = mp.mpc(0, -2); hF = -muv**2
    argv = (muv, wv, Lv, mv)
    # mode from C3: own computation of the eps^1, harmonic +1 coefficient for (Q, Qb) = (1, 0), (0, 1)
    def first_order(Q, Qb, T):
        t = [{0: muv}, {1: T, -1: mp.conj(T)}, {}]
        q = [{}, {1: Q, -1: mp.conj(Qb)}, {}]
        qb = [{}, {1: Qb, -1: mp.conj(Q)}, {}]
        return t, q, qb
    def T_of(Q, Qb):
        A = 4j*muv*Q/(1j*nuv + 2j*muv)
        return 2*muv*(Q + Qb - A)/(1j*nuv - 2j*muv)
    def variables(t, q, qb):
        ti = [{0: 1/muv}, {h: -c/muv**2 for h, c in t[1].items()}, {}]
        ti = add(ti, [{}, {}, {h: -c/muv**2 for h, c in t[2].items()}], [{}, {}, {h: c/muv**3 for h, c in mul(t, t)[2].items()}])
        sig = add(scal(dl, t), scal(2, q), scal(-2, qb))
        a = add(q, qb, scal(-dl/2, t), scal(mp.mpf(-1)/2, mul(der(t, nuv), ti)))
        qs, qbs = [q], [qb]
        for j in range(6):
            qs.append(add(der(qs[-1], nuv), scal(-1, mul(sig, qs[-1]))))
            qbs.append(add(der(qbs[-1], nuv), mul(sig, qbs[-1])))
        item1 = add(der(a, nuv), S0(-hF), mul(a, a), scal(2*dl, mul(t, q)))
        return [t, ti, a] + qs + qbs, item1
    def row_series(k, v):
        c0, g, H = GH[k]
        out = [{0: c0(*argv)}, {}, {}]
        for o in (1, 2):
            for i in range(17):
                gi = g[i](*argv)
                if gi != 0:
                    for h, c in v[i][o].items():
                        out[o][h] = out[o].get(h, 0) + gi*c
        for i in range(17):
            for j in range(i, 17):
                hij = H[i][j](*argv)
                if hij == 0:
                    continue
                f = hij if i == j else 2*hij
                for h1, c1 in v[i][1].items():
                    for h2, c2 in v[j][1].items():
                        out[2][h1+h2] = out[2].get(h1+h2, 0) + f*c1*c2/2
        return out
    cols = []
    for Q, Qb in ((1, 0), (0, 1)):
        v, _ = variables(*first_order(mp.mpc(Q), mp.mpc(Qb), T_of(mp.mpc(Q), mp.mpc(Qb))))
        cols.append(row_series("C3", v)[1].get(1, 0))
    Q, Qb = cols[1], -cols[0]
    s = max(abs(Q), abs(Qb)); Q, Qb = Q/s, Qb/s
    T = T_of(Q, Qb)
    # first order check on all eleven equations
    v, it1 = variables(*first_order(Q, Qb, T))
    eqs1 = [it1] + [row_series(k, v) for k in order]
    first = max(abs(c) for e in eqs1 for c in e[1].values())
    base0 = max(abs(e[0].get(0, 0)) for e in eqs1)
    # second order: unknowns x (9 real)
    def second(x):
        T0v, T2v, k0v, Q2v, B2v = x[0], mp.mpc(x[1], x[2]), mp.mpc(x[3], x[4]), mp.mpc(x[5], x[6]), mp.mpc(x[7], x[8])
        t, q, qb = first_order(Q, Qb, T)
        t[2] = {0: mp.mpc(T0v), 2: T2v, -2: mp.conj(T2v)}
        q[2] = {0: k0v, 2: Q2v, -2: B2v}
        qb[2] = {0: mp.conj(k0v), 2: mp.conj(B2v), -2: mp.conj(Q2v)}
        v, it1 = variables(t, q, qb)
        eqs = [it1] + [row_series(k, v) for k in order]
        out, odd = [], 0
        for e in eqs:
            for h in (0, 2, -2):
                out.append(e[2].get(h, 0))
            odd = max(odd, abs(e[2].get(1, 0)), abs(e[2].get(-1, 0)))
        return out, odd
    z0, odd = second([0]*9)
    Lc = []
    for k in range(9):
        x = [0]*9; x[k] = 1
        zk, _ = second(x)
        Lc.append([a - b for a, b in zip(zk, z0)])
    # real system: rows = Re, Im of the 33 complex equations, each complex equation normalised
    A, b, labels = [], [], []
    names = ["item1"] + order
    for r in range(len(z0)):
        nrm = max([abs(z0[r])] + [abs(Lc[k][r]) for k in range(9)])
        if nrm == 0:
            continue
        for part in (mp.re, mp.im):
            A.append([part(Lc[k][r])/nrm for k in range(9)]); b.append(-part(z0[r])/nrm)
            labels.append((names[r//3], (0, 2, -2)[r % 3]))
    A = mp.matrix(A); b = mp.matrix(b)
    U, Sg, V = mp.svd_r(A)
    x = mp.lu_solve(A.T*A, A.T*b)
    res = A*x - b
    rel = mp.norm(res)/mp.norm(b)
    # harmonic 0 and harmonic 2 separately
    def sub(sel):
        idx = [i for i, l in enumerate(labels) if l[1] in sel]
        As = mp.matrix([[A[i, j] for j in range(9)] for i in idx]); bs = mp.matrix([b[i] for i in idx])
        cols = [j for j in range(9) if any(abs(As[i, j]) > mp.mpf(10)**-30 for i in range(len(idx)))]
        Asc = mp.matrix([[As[i, j] for j in cols] for i in range(len(idx))])
        xs = mp.lu_solve(Asc.T*Asc, Asc.T*bs)
        return mp.norm(Asc*xs - bs)/mp.norm(bs), len(cols)
    r0, n0 = sub((0,)); r2, n2 = sub((2, -2))
    print(f"mu={mp.nstr(muv,10)} nu={mp.nstr(nuv,10)}: base residual {mp.nstr(base0,2)}, first-order residual "
          f"{mp.nstr(first,2)}, eps^2 first harmonic {mp.nstr(odd,2)}")
    print(f"   singular values of the 66x9 normalised second-order matrix L: max {mp.nstr(max(Sg),3)}, "
          f"min {mp.nstr(min(Sg),3)}")
    print(f"   min_x |Q + L x| / |Q| (all eleven equations, harmonics 0, +-2): {mp.nstr(rel, 6)}")
    print(f"   harmonic 0 alone ({n0} unknowns): {mp.nstr(r0, 6)};  harmonics +-2 alone ({n2} unknowns): {mp.nstr(r2, 6)}")

pts = [l.split() for l in open(os.path.join(HERE, "p9_points.txt")) if not l.startswith("#")]
for i, p in enumerate(pts, 1):
    print(f"helix {i}:")
    run(p)
print(f"done: {time.time()-T0clock:.1f} s")
