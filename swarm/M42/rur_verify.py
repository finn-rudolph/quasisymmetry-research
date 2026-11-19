"""M42: EXACT verification over Q (python-flint) of the RUR of the stage-9 core of (AX)(i) at p0 = (1,-2,3/2):
 (1) w squarefree (gcd(w, w') = 1) and d = w';  (2) d^{D_j} f_j(x(T)) = 0 mod w for the 5 stage-9 polynomials;
 (3) det Jacobian(x(T)) * d^k is coprime to w (all 536 points simple);
 (4) for the 13 stage-10 polynomials g_k: gcd(w, d^{D_k} g_k(x(T)) mod w) -> the common gcd must be 1.
x_i = -v_i(T)/(c_i d(T)) for the variables with numerators, T for the separating variable (linear form = unit vector).
usage: rur_verify.py RUR.json CORE.json"""
import sys, os, json, time
sys.set_int_max_str_digits(0)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m42lib import *
from flint import fmpq_poly, fmpq, fmpz_poly
t0 = time.time()
R = json.load(open(sys.argv[1]))
assert R['vars'] == X
k_sep = R['lin'].index(1); assert sorted(R['lin']) == [0, 0, 0, 0, 1]
w = fmpq_poly([int(c) for c in R['w']]); d = fmpq_poly([int(c) for c in R['d']])
others = [i for i in range(5) if i != k_sep]
u = {}
for j, i in enumerate(others):
    u[i] = fmpq_poly([int(c) for c in R['v'][j]]) * fmpq(-1, int(R['c'][j]))     # x_i = u_i / d
T = fmpq_poly([0, 1])
print('deg w', w.degree(), 'lead', w[w.degree()] == 1, '; d == w\':', d == w.derivative(), flush=True)
g = w.gcd(w.derivative())
print('(1) gcd(w, w\') =', g, ' %.1fs' % (time.time() - t0), flush=True)
cache = {}
def pw(i, k):
    """(u_i or T or d)^k mod w"""
    key = (i, k)
    if key not in cache:
        base = T if i == k_sep else (d if i == 'd' else u[i])
        cache[key] = fmpq_poly([1]) if k == 0 else (pw(i, k - 1) * base) % w
    return cache[key]
def evalh(q):
    """d^D q(x(T)) mod w, D = total degree of q in the 4 non-separating variables (homogenising with d)"""
    D = max(sum(e[i] for i in others) for e in q)
    acc = fmpq_poly([])
    for e, c in q.items():
        t = pw('d', D - sum(e[i] for i in others))
        for i in range(5):
            if e[i]:
                t = (t * pw(i, e[i])) % w
        acc += t * fmpq(c.numerator, c.denominator)
    return acc % w, D
core = load_slice(sys.argv[2], stage=10)
F, Gs = core[:5], core[5:]
assert all(set(F[j]) == set(load_slice(sys.argv[2], stage=9)[j]) for j in range(5))
for j, q in enumerate(F):
    r, D = evalh(q)
    print('(2) f_%d: d^%d f(x(T)) mod w is zero: %s  %.1fs' % (j, D, r == 0, time.time() - t0), flush=True)
# Jacobian: entries d^{D_j} * (df_j/dx_i)(x(T)) for i in others need a d-power correction: x_i = u_i/d
def deriv(q, i):
    out = {}
    for e, c in q.items():
        if e[i]:
            e2 = list(e); e2[i] -= 1
            out[tuple(e2)] = out.get(tuple(e2), 0) + c * e[i]
    return out
M = [[evalh(deriv(F[j], i))[0] if deriv(F[j], i) else fmpq_poly([]) for i in range(5)] for j in range(5)]
Dm = [[max(sum(e[k] for k in others) for e in deriv(F[j], i)) if deriv(F[j], i) else 0 for i in range(5)] for j in range(5)]
# true entry = M[j][i] / d^Dm[j][i]; scale row j by d^{max_i Dm[j][i]}
rows = []
for j in range(5):
    mx = max(Dm[j])
    rows.append([(M[j][i] * pw('d', mx - Dm[j][i])) % w for i in range(5)])
def det(A):
    n = len(A)
    if n == 1:
        return A[0][0]
    s = fmpq_poly([])
    for c in range(n):
        if A[0][c] == 0:
            continue
        minor = [row[:c] + row[c + 1:] for row in A[1:]]
        term = (A[0][c] * det(minor)) % w
        s = s + term if c % 2 == 0 else s - term
    return s % w
J = det(rows)
print('(3) gcd(w, scaled det J) =', w.gcd(J) if J != 0 else 'det = 0 mod w', ' %.1fs' % (time.time() - t0), flush=True)
gg = w
for k, q in enumerate(Gs):
    r, D = evalh(q)
    gk = w.gcd(r) if r != 0 else w
    gg = gg.gcd(r) if r != 0 else gg
    print('(4) g_%d: deg gcd(w, R_k) = %d; running common gcd degree %d  %.1fs' % (k, gk.degree(), gg.degree(), time.time() - t0), flush=True)
    if gg.degree() == 0:
        break
print('RESULT: squarefree %s; stage-9 identities %s; common gcd with stage 10: degree %d' % (g.degree() == 0, 'see (2)', gg.degree()))
