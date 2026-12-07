"""Referee's own check of M149 Proposition 9 (quadrupole-free helix, reversible constants).

Independent of the lane's code: own parser of rows_q.txt (sympy), own linearisation, own elimination of the base
constants, own Newton refinement (mpmath, 50 digits) of the six points of the lane's table on ALL linearised rows.
Run: swarm/sw run M149 swarm/M149/review/p9_linear.py   (from the repository root)
"""
import re, sys, time, pickle, os
import sympy as sp
import mpmath as mp

ROWS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "attach", "rows", "rows_q.txt")
T0 = time.time()
names_q = [f"q{j}" for j in range(7)]; names_qb = [f"qb{j}" for j in range(7)]
consts = "dl hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
S = {n: sp.Symbol(n) for n in ["t", "ti", "a"] + names_q + names_qb + consts}
mu, lam, nu = sp.symbols("mu lam nu")
Q, Qb = sp.symbols("Q Qb")
jets = [S[n] for n in names_q + names_qb]

rows = {}
for line in open(ROWS):
    m = re.match(r"poly (\w+) = (.*);\s*$", line)
    if m:
        rows[m.group(1)] = m.group(2)
order = ["C3", "W11", "R0_Xi", "R1_W12", "R2_W21", "R3_H04", "R4_H13", "R5_H22", "R6_H31", "R7_H40"]
assert sorted(rows) == sorted(order), rows.keys()

def trunc1(text):
    """parse a row, keep its terms of total degree <= 1 in the 14 jet variables (exact)"""
    terms = re.findall(r"[+-]?[^+-]+", text.replace("^", "**").replace("e-", "E-"))
    out0, out1 = [], []
    for tm in terms:
        e = sp.sympify(tm, locals=S)
        deg = sp.Poly(e, *jets).total_degree() if any(e.has(j) for j in jets) else 0
        if deg == 0:
            out0.append(e)
        elif deg == 1:
            out1.append(e)
    return sp.Add(*out0), sp.Add(*out1)

trunc = {k: trunc1(rows[k]) for k in order}
print(f"parsed and truncated the ten q-form rows: {time.time()-T0:.1f} s")

# base point: t = mu, q = 0, a = i mu (omega = 1, delta = -2i), hF = -mu^2, reversible constants
I = sp.I
base = {S["t"]: mu, S["ti"]: 1/mu, S["a"]: I*mu, S["dl"]: -2*I, S["hF"]: -mu**2,
        S["omG"]: 0, S["lFG"]: 0, S["mFFG"]: 0, S["mGGG"]: 0}
zero_jets = {j: 0 for j in jets}

def at_base(e, extra=None):
    e = e.subs(base)
    if extra:
        e = e.subs(extra)
    return sp.expand(e)

const = {k: at_base(trunc[k][0]) for k in order}
# solve the base relations one row at a time, as the lane says: C3 -> hFF, W11 -> lFF, R0 -> hFFF, R1 -> mFFF, R5 -> hFFFF
sol = {}
for row, c in (("C3", "hFF"), ("W11", "lFF"), ("R0_Xi", "hFFF"), ("R1_W12", "mFFF"), ("R5_H22", "hFFFF")):
    e = sp.expand(const[row].subs(sol))
    s = sp.solve(e, S[c], dict=True)
    assert len(s) == 1, (row, s)
    sol[S[c]] = sp.simplify(s[0][S[c]])
    # the solution must be real (no I)
    assert sp.simplify(sp.im(sol[S[c]].subs({x: sp.Symbol(str(x), real=True) for x in sol[S[c]].free_symbols}))) == 0, (row, c)
    print(f"base relation from {row}: {c} =", sp.expand(sol[S[c]]))
for row in order:
    r = sp.simplify(sp.expand(const[row].subs(sol)))
    print(f"base value of {row} after the five relations:", r)

# lane's formulas (reversible case), compare
w, L, m = S["omF"], S["lGG"], S["mFGG"]
lane = {S["hFF"]: -(1 + w)*mu**2,
        S["lFF"]: -(w**2 + L*mu**2 - mu**3/2 - 6*w + 12),
        S["hFFF"]: 2*L*mu**4 - mu**5/2 + (3*w**2 - 31*w + 66)*mu**2,
        S["mFFF"]: 2*w**3 - (4*mu**3 + 18)*w**2 + (51*mu**3 + 108)*w/2 + mu**2*L - mu**2*m - (73*mu**3 + 96)/2,
        S["hFFFF"]: 36*mu**5*w**2 - 296*mu**5*w - mu**4*w*L + sp.Rational(1205, 2)*mu**5 + 26*mu**4*L + 3*mu**4*m
                    - 4*mu**2*w**2 + 26*mu**2*w - 42*mu**2}
for k in lane:
    print(f"lane's formula for {k} agrees:", sp.simplify(sp.expand(sol[k].subs(sol) - lane[k].subs(lane))) == 0
          if k != S["hFFFF"] else sp.simplify(sp.expand(sol[k] - lane[k].subs({S['mFFF']: lane[S['mFFF']]}))) == 0)

# linearisation on a mode: dq_j = (lam + 2 i mu)^j Q, dqb_j = (lam - 2 i mu)^j Qb, own formulas for A and T
A = 4*I*mu*Q/(lam + 2*I*mu)
T = 2*mu*(Q + Qb - A)/(lam - 2*I*mu)
# check item 1 and the definition of a on the mode, independently: a = q + qb - dl t/2 - t'/(2t), a' = hF - a^2 - 2 dl t q
da_def = Q + Qb - (-2*I)*T/2 - lam*T/(2*mu)
assert sp.simplify(da_def - A) == 0
assert sp.simplify(lam*A - (-2*(I*mu)*A - 2*(-2*I)*mu*Q)) == 0
forms = {}
for k in order:
    lin = trunc[k][1]
    tot = 0
    for j in range(7):
        tot += sp.diff(lin, S[f"q{j}"]) * (lam + 2*I*mu)**j * Q + sp.diff(lin, S[f"qb{j}"]) * (lam - 2*I*mu)**j * Qb
    c0 = trunc[k][0]
    tot += (sp.diff(c0, S["t"]) - S["ti"]**2*sp.diff(c0, S["ti"])) * T + sp.diff(c0, S["a"]) * A
    tot = at_base(tot, sol)
    tot = sp.expand(sp.together(tot))
    cQ = sp.together(sp.diff(tot, Q)); cQb = sp.together(sp.diff(tot, Qb))
    forms[k] = (cQ, cQb)
print(f"linear forms built: {time.time()-T0:.1f} s")

# numerical part: refine the six points of the lane's table (mu, nu, omF, lGG, mFGG) on all nine 2x2 minors against C3
mp.mp.dps = 50
args = (mu, nu, w, L, m)
F = {k: (sp.lambdify(args, forms[k][0].subs(lam, I*nu), "mpmath"), sp.lambdify(args, forms[k][1].subs(lam, I*nu), "mpmath"))
     for k in order}
def minors(x):
    c3 = (F["C3"][0](*x), F["C3"][1](*x))
    out = []
    for k in order[1:]:
        f = (F[k][0](*x), F[k][1](*x))
        s = abs(f[0]*c3[1]) + abs(f[1]*c3[0]) + mp.mpf(10)**-60
        out.append((f[0]*c3[1] - f[1]*c3[0]) / s)      # normalised minor
    return out
def resid(x):
    r = []
    for z in minors(x):
        r += [mp.re(z), mp.im(z)]
    return r
table = [(0.091861968, 0.081382773, 3.951649945, 2.554438560, -10.101390312),
         (0.534945774, 0.824971253, 4.757353402, -1.900365785, 6.228353490),
         (0.548186126, 0.644421439, 4.456516819, -2.609199609, 9.962062554),
         (0.664700818, 0.185656443, 4.609496879, -2.492289477, 11.049393198),
         (0.673524747, 5.482767355, 6.019310001, -69.197213599, -825.058713917),
         (1.545875085, 3.532767289, 4.256734668, 0.082648980, -23.570410672)]
def gauss_newton(x0, iters=30):
    x = mp.matrix([mp.mpf(v) for v in x0])
    for it in range(iters):
        r = mp.matrix(resid(list(x)))
        n = len(r); J = mp.matrix(n, 5)
        h = mp.mpf(10)**-25
        for j in range(5):
            xp = x.copy(); xp[j] += h
            rp = mp.matrix(resid(list(xp)))
            for i in range(n):
                J[i, j] = (rp[i] - r[i]) / h
        dx = mp.lu_solve(J.T*J, -(J.T*r))
        x = x + dx
        if mp.norm(dx) < mp.mpf(10)**-40:
            break
    return x, mp.norm(mp.matrix(resid(list(x))))
results = []
for i, x0 in enumerate(table, 1):
    x, rn = gauss_newton(x0)
    c3 = (F["C3"][0](*x), F["C3"][1](*x))
    vals = [mp.nstr(abs(z), 3) for z in minors(list(x))]
    hF = -x[0]**2
    print(f"helix {i}: mu={mp.nstr(x[0],12)} nu={mp.nstr(x[1],12)} omF={mp.nstr(x[2],12)} lGG={mp.nstr(x[3],12)} "
          f"mFGG={mp.nstr(x[4],12)} hF={mp.nstr(hF,8)}  |all 18 real residuals|={mp.nstr(rn,3)}")
    print("   normalised minors (W11, R0..R7):", vals)
    print("   C3 form coefficients (cQ, cQb):", mp.nstr(c3[0], 8), mp.nstr(c3[1], 8))
    results.append([str(v) for v in x])
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "p9_points.txt"), "w").write("# The six refined points of Prop. 9 (mu, nu, omF, lGG, mFGG), 50 digits, from p9_linear.py\n" + "".join(" ".join(x) + "\n" for x in results))
print(f"done: {time.time()-T0:.1f} s")
