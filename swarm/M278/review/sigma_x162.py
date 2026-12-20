"""M278 referee. Independent symbolic re-derivation of Sigma (quadratic-first transport with free shear on the
matched conic, literal P5) in X162's Cartesian engine (swarm/X162/cartesian.py, b29712d1), WITHOUT the lane's
engine (X87 boozer.py) or its pivot code.

Matched conic (lambda = n/omega = 1): p = D log k + x = 0 and Y = tau - I2 + n/K = 0, so all P_i = T_i = 0.
Riccati then reads Dx = x^2 + n^2 (1 - ki^4), Dk = -k x, and on the conic x^2 = n^2 (2 A ki^2 - 1 - ki^4).
Pair in beta_2: c (u^2 - v^2) + 2 d u v with c + i d = (a + i b)(xi + i eta), xi = K - A, eta = K x / n.
Each raw row reduces to R0(k) + x R1(k) (Laurent in k); every coefficient must vanish.
Also: (i) checks that no raw P5 monomial contains j2 together with c or d (additivity of the two ACCEPTED settings);
(ii) solves the coefficient equations with sympy in my own order and prints what is left.
"""
import sys, time
sys.path.insert(0, "swarm/X162"); sys.path.insert(0, ".")
import sympy as sp
from flint import fmpq_mpoly_ctx
import cartesian as C

t0 = time.time()
orig = C.data
def data(top, plateau):
    S, beta, I, G, om = orig(top, plateau)
    g, u, v = C.g, C.u, C.v
    beta = dict(beta); beta[2] = beta[2] + g['c']*(u*u - v*v) + 2*g['d']*u*v
    return S, beta, I, G, om
C.data = data
rows = C.raw(4, plateau=False)
C.data = orig
print("raw rows (terms):", {k: len(f) for k, f in rows.items()}, f"{time.time()-t0:.1f}s", flush=True)

# (i) cross monomials j2 * (c or d)
ij2, ic, id_ = C.names.index('j2'), C.names.index('c'), C.names.index('d')
for key, f in rows.items():
    cross = [m for m in f.to_dict() if m[ij2] > 0 and (m[ic] > 0 or m[id_] > 0)]
    used = sorted({C.names[i] for m in f.to_dict() for i, e in enumerate(m) if e})
    print(f"{key}: monomials with j2*(c|d): {len(cross)};  variables: {' '.join(used)}")

# substitution ring
prof = "b20 b11 b02 c30 c21 c12 c03 e40 e31 e22 e13 e04 I2 I4 pp pp2 j2".split()
nn = ["k", "ki", "x", "nu", "ni", "A", "a", "b"] + prof
R2 = fmpq_mpoly_ctx.get(nn)
h = dict(zip(nn, R2.gens()))
k, ki, x, n, ni, A = (h[t] for t in ["k", "ki", "x", "nu", "ni", "A"])
K = k*k
xi, eta = K - A, K*x*ni
cc = h['a']*xi - h['b']*eta
dd = h['a']*eta + h['b']*xi
img = []
for nm in C.names:
    if nm in ("u", "v"):
        img.append(R2.constant(0))
    elif nm[0] in "PT" and nm[1:].isdigit():
        img.append(R2.constant(0))
    elif nm == "c":
        img.append(cc)
    elif nm == "d":
        img.append(dd)
    elif nm in h:
        img.append(h[nm])
    else:
        img.append(R2.constant(0))   # other oscillators, higher profiles: zero (c03 kept)

X2 = n*n*(2*A*ki*ki - 1 - ki**4)
def reduce(f):
    # x^2 -> X2, then k*ki -> 1, n*ni -> 1
    while True:
        q, r = divmod(f, x*x)
        if q == 0:
            break
        f = r + q*X2
    f = (f % (k*ki - 1)) % (n*ni - 1)
    return f

# sanity: the conic data satisfy the Riccati rates used by X162 (p = 0, Y = 0)
Dk = -k*x
Dx = x*x + n*n*(1 - ki**4)
lhs = reduce(2*x*Dx)                         # D(x^2)
rhs = reduce(sum(X2.derivative(t)*dt for t, dt in [("ki", ki*x)]))   # D ki = ki (x - p) = ki x
assert reduce(lhs - rhs) == 0, "conic not consistent with Riccati"
# pair transport: D(c + i d) = 2 i n (c + i d)  <=> D c = -2 n d, D d = 2 n c ; D xi = 2 K Dk/k..., check
def Dconic(f):
    return reduce(f.derivative("k")*Dk + f.derivative("ki")*(ki*x) + f.derivative("x")*Dx)
assert reduce(Dconic(cc) + 2*n*dd) == 0 and reduce(Dconic(dd) - 2*n*cc) == 0
print("conic consistent with Riccati and the pair law", flush=True)

eqs = {}
for key, f in rows.items():
    g = reduce(f.compose(*img))
    # collect by (power of k or ki, power of x)
    coll = {}
    ik, iki, ix = nn.index("k"), nn.index("ki"), nn.index("x")
    for mon, cf in g.to_dict().items():
        e = (mon[ik] - mon[iki], mon[ix])
        rest = list(mon); rest[ik] = rest[iki] = rest[ix] = 0
        coll.setdefault(e, R2.constant(0))
        coll[e] += R2.from_dict({tuple(rest): cf})
    for e, c0 in coll.items():
        if c0 != 0:
            eqs[(key,) + e] = c0
    print(key, "coefficient equations:", sorted(e for e in coll if coll[e] != 0), flush=True)

# to sympy (nu -> n, I2 -> n*v later)
S = {t: sp.Symbol(t) for t in nn}
def tosym(f):
    return sp.sympify(str(f).replace("^", "**"), locals=S)
E = {key: sp.expand(tosym(f).subs(S['ni'], 1/S['nu']).subs(S['c03'], 0)) for key, f in eqs.items()}
nsym, vsym = sp.symbols('n v')
E = {key: sp.factor(sp.together(e.subs({S['nu']: nsym, S['I2']: nsym*vsym}))) for key, e in E.items()}
order = ["Q2", "C32", "Q3", "C42", "C43", "Q4"]
unknowns = [S[t] for t in "b20 b11 b02 c30 c21 c12 e40 e31 e22 e13 e04 I4 pp pp2 j2 a b".split()]
sol = {}
for lev in (["Q2"], ["C32", "Q3"], ["C42", "C43", "Q4"]):
    cur = {key: sp.factor(sp.together(e.subs(sol))) for key, e in E.items() if key[0] in lev}
    cur = {key: e for key, e in cur.items() if e != 0}
    # repeatedly solve any equation linear in one unknown with a coefficient free of unknowns
    progress = True
    while progress:
        progress = False
        for key, e in sorted(cur.items(), key=lambda t: len(str(t[1]))):
            num = sp.numer(sp.together(e))
            for z in unknowns:
                if z in sol or not num.has(z):
                    continue
                if sp.degree(num, z) != 1:
                    continue
                cz = sp.expand(num).coeff(z, 1)
                if any(cz.has(w) for w in unknowns if w not in sol):
                    continue
                if cz.has(nsym, vsym, S['A']) or cz.is_number:
                    val = sp.factor(sp.solve(num, z)[0])
                    sol[z] = val
                    print(f"  solve {z} from {key}: pivot {sp.factor(cz)}", flush=True)
                    sol = {w: sp.factor(sp.together(t.subs(z, val))) for w, t in sol.items()}
                    cur = {kk: sp.factor(sp.together(ee.subs(z, val))) for kk, ee in cur.items()}
                    cur = {kk: ee for kk, ee in cur.items() if ee != 0}
                    progress = True
                    break
            if progress:
                break
    print(f"after {lev}: {len(cur)} equations left", flush=True)
    for key, e in cur.items():
        print("   LEFT", key, sp.factor(sp.numer(sp.together(e))))
for z, val in sol.items():
    print("SOL", z, "=", val)
# lane's claims
Av, y = S['A'], sp.Symbol('y')
Fq = (Av**2 - 1)*(4*y**2*vsym**2*(3*Av*vsym**2 + Av - 2*vsym) + 2*y*(4*vsym**2 - 1)) - 3*Av + 8*vsym
print("lane F_q (n^2 = y):", Fq)
if S['b'] in sol and S['j2'] in sol:
    print("V + j2 - n(1-2 A I2^2)/4 =", sp.simplify(sol[S['b']] + sol[S['j2']] - nsym*(1 - 2*Av*nsym**2*vsym**2)/4))
print(f"done {time.time()-t0:.1f}s")
