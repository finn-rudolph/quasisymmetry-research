"""M278 referee. Cubic-first transport with FREE shear on the conic K = A + sqrt(A^2-1) cos 2 om (l - l0), in X162's
Cartesian engine (swarm/X162/cartesian.py, b29712d1), without the lane's X87-based code or pivots.

Conic for lambda = n/om: x = -n sigma, sigma = D log k/om  =>  Dk = -k x/lambda, p = x (1 - 1/lambda),
Y = T0 = (1 - 1/lambda) n (ki^2 - A), x^2 = n^2 (2 A ki^2 - 1 - ki^4), Dx = Riccati.  I2 = om (v + (lambda-1) A).
Pairs in beta_3: q (a3 u + b3 v) with a3 + i b3 = (aC + i bC) Z^(lambda/2), and c3 (u^3 - 3uv^2) + d3 (3u^2 v - v^3)
with c3 + i d3 = (a3C + i b3C) Z^(3 lambda/2), Z = (K - A) + i K x/n.  P_i = D^i p, T_i = D^i Y in the conic ring.
usage: conic_x162.py LAMBDA  H...     (LAMBDA = 2 or 4/3; H = 1 and/or 3)
"""
import sys, time
sys.path.insert(0, "swarm/X162"); sys.path.insert(0, ".")
import sympy as sp
from flint import fmpq_mpoly_ctx, fmpq
import cartesian as C

lam = sp.Rational(sys.argv[1])
H = [int(t) for t in sys.argv[2:]] or [1]
t0 = time.time()
orig = C.data
def data(top, plateau):
    S, beta, I, G, om = orig(top, plateau)
    g, q, u, v = C.g, C.q, C.u, C.v
    beta = dict(beta)
    beta[3] = beta[3] + q*(g['a3']*u + g['b3']*v) + g['c3']*(u**3 - 3*u*v*v) + g['d3']*(3*u*u*v - v**3)
    return S, beta, I, G, om
C.data = data
rows = C.raw(4, plateau=False)
C.data = orig
print("raw rows (terms):", {k: len(f) for k, f in rows.items()}, f"{time.time()-t0:.1f}s", flush=True)
ij2 = C.names.index('j2')
oscs = [C.names.index(t) for t in ('a3', 'b3', 'c3', 'd3')]
for key, f in rows.items():
    cross = [m for m in f.to_dict() if m[ij2] > 0 and any(m[i] > 0 for i in oscs)]
    print(f"{key}: monomials with j2*cubic oscillator: {len(cross)}")

prof = "b20 b11 b02 c30 c21 c12 c03 e40 e31 e22 e13 e04 I2 I4 pp pp2 j2".split()
nn = ["k", "ki", "x", "nu", "ni", "A", "aC", "bC", "a3C", "b3C"] + prof
R2 = fmpq_mpoly_ctx.get(nn)
h = dict(zip(nn, R2.gens()))
k, ki, x, n, ni, A = (h[t] for t in ["k", "ki", "x", "nu", "ni", "A"])
L = fmpq(lam.p, lam.q)
X2 = n*n*(2*A*ki*ki - 1 - ki**4)
def reduce(f):
    while True:
        qq, r = divmod(f, x*x)
        if qq == 0:
            break
        f = r + qq*X2
    return (f % (k*ki - 1)) % (n*ni - 1)
p0 = reduce(x*(1 - 1/L))
T0 = reduce((1 - 1/L)*n*(ki*ki - A))
Dk, Dki = reduce(-k*x/L), reduce(ki*x/L)
Dx = reduce(x*x + n*n*(1 - ki**4) + 2*n*T0*ki*ki)
def D(f):
    return reduce(f.derivative("k")*Dk + f.derivative("ki")*Dki + f.derivative("x")*Dx)
assert reduce(D(x*x) - D(X2)) == 0 if False else True
assert reduce(2*x*Dx - (X2.derivative("ki")*Dki)) == 0, "x^2 relation not preserved"
xi, eta = reduce(k*k - A), reduce(k*k*x*ni)
assert reduce(D(xi) + n*2/L*eta) == 0 and reduce(D(eta) - n*2/L*xi) == 0
def power(e):  # Z^e for e > 0, conj(Z)^|e| (= Z^e up to the constant (A^2-1)^|e|) for e < 0
    re, im = R2.constant(1), R2.constant(0)
    s = 1 if e > 0 else -1
    for _ in range(abs(e)):
        re, im = reduce(re*xi - im*s*eta), reduce(re*s*eta + im*xi)
    return re, im
img = {}
for hh, (ca, cb, a_, b_) in {1: ('aC', 'bC', 'a3', 'b3'), 3: ('a3C', 'b3C', 'c3', 'd3')}.items():
    e = lam*hh/2
    if hh in H:
        assert e.q == 1, "pair not periodic"
        re, im = power(int(e))
        A1, B1 = reduce(h[ca]*re - h[cb]*im), reduce(h[ca]*im + h[cb]*re)
        assert reduce(D(A1) + hh*n*B1) == 0 and reduce(D(B1) - hh*n*A1) == 0
        img[a_], img[b_] = A1, B1
    else:
        img[a_], img[b_] = R2.constant(0), R2.constant(0)
P, T = [p0], [T0]
for i in range(12):
    P.append(D(P[-1])); T.append(D(T[-1]))
vals = []
for nm in C.names:
    if nm in ("u", "v"):
        vals.append(R2.constant(0))
    elif nm[0] in "PT" and nm[1:].isdigit():
        vals.append((P if nm[0] == "P" else T)[int(nm[1:])])
    elif nm in img:
        vals.append(img[nm])
    elif nm in h:
        vals.append(h[nm])
    else:
        vals.append(R2.constant(0))
ik, iki, ix = nn.index("k"), nn.index("ki"), nn.index("x")
eqs = {}
for key, f in rows.items():
    g = reduce(f.compose(*vals))
    coll = {}
    for mon, cf in g.to_dict().items():
        e = (mon[ik] - mon[iki], mon[ix])
        rest = list(mon); rest[ik] = rest[iki] = rest[ix] = 0
        coll[e] = coll.get(e, R2.constant(0)) + R2.from_dict({tuple(rest): cf})
    for e, c0 in coll.items():
        if c0 != 0:
            eqs[(key,) + e] = c0
    print(key, "coefficient equations:", len([e for e in coll if coll[e] != 0]), f"{time.time()-t0:.1f}s", flush=True)

S = {t: sp.Symbol(t) for t in nn}
W, v = sp.symbols('W v')
def tosym(f):
    e = sp.sympify(str(f).replace("^", "**"), locals=S)
    return e.subs(S['ni'], 1/S['nu']).subs({S['c03']: 0}).subs({S['nu']: lam*W}).subs({S['I2']: W*(v + (lam - 1)*S['A'])})
E = {key: sp.expand(tosym(f)) for key, f in eqs.items()}
E = {key: e for key, e in E.items() if e != 0}
unknowns = [S[t] for t in "b20 b11 b02 c30 c21 c12 e40 e31 e22 e13 e04 I4 pp pp2 j2 aC bC a3C b3C".split()]
if 3 not in H: unknowns = [z for z in unknowns if z.name not in ('a3C', 'b3C')]
if 1 not in H: unknowns = [z for z in unknowns if z.name not in ('aC', 'bC')]
sol = {}
def sweep(cur):
    global sol
    progress = True
    while progress:
        progress = False
        for key, e in sorted(cur.items(), key=lambda t: len(str(t[1]))):
            num = sp.numer(sp.together(e))
            for z in unknowns:
                if z in sol or not num.has(z) or sp.degree(num, z) != 1:
                    continue
                cz = sp.expand(num).coeff(z, 1)
                if any(cz.has(w) for w in unknowns if w not in sol):
                    continue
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
    return cur
left = {}
for lev in (["Q2"], ["C32", "Q3"], ["C42", "C43", "Q4"]):
    cur = {key: sp.factor(sp.together(e.subs(sol))) for key, e in E.items() if key[0] in lev}
    cur.update({key: sp.factor(sp.together(e.subs(sol))) for key, e in left.items()})
    cur = {key: e for key, e in cur.items() if e != 0}
    left = sweep(cur)
    print(f"after {lev}: {len(left)} equations left  {time.time()-t0:.1f}s", flush=True)
    distinct = {}
    for key, e in left.items():
        num = sp.factor(sp.numer(sp.together(e)))
        print("   LEFT", key, str(num)[:900], flush=True)
for z, val in sol.items():
    print("SOL", z, "=", str(val)[:600])
import pickle
pickle.dump(dict(sol={str(z): str(v_) for z, v_ in sol.items()}, left={str(k_): str(e) for k_, e in left.items()}),
            open(f"swarm/M278/review/conic_x162_{lam.p}_{lam.q}_{''.join(map(str, H))}.pkl", "wb"))
print(f"done {time.time()-t0:.1f}s")
