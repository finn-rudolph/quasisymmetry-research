"""M42: check the char-0 RUR of the stage-9 core at p0 modulo primes q (CLAIM level): w squarefree mod q, the 5 stage-9
polynomials vanish on x(T) mod (w, q), Jacobian coprime to w, and gcd(w, stage-10 polys at x(T)) = 1 mod q.
usage: rur_check_modp.py RUR.json CORE.json q1 [q2 ...]"""
import sys, os, json, time
sys.set_int_max_str_digits(0)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m42lib import *
from flint import nmod_poly
R = json.load(open(sys.argv[1])); core = load_slice(sys.argv[2], stage=10)
F, Gs = core[:5], core[5:]
k_sep = R['lin'].index(1); others = [i for i in range(5) if i != k_sep]
for q in map(int, sys.argv[3:]):
    t0 = time.time()
    w = nmod_poly([int(c) % q for c in R['w']], q); d = nmod_poly([int(c) % q for c in R['d']], q)
    assert w.degree() == 536
    u = {}
    for j, i in enumerate(others):
        cj = int(R['c'][j]) % q; assert cj
        u[i] = nmod_poly([int(c) % q for c in R['v'][j]], q) * (q - pow(cj, -1, q))
    T = nmod_poly([0, 1], q)
    cache = {}
    def pw(i, k):
        if (i, k) not in cache:
            base = T if i == k_sep else (d if i == 'd' else u[i])
            cache[(i, k)] = nmod_poly([1], q) if k == 0 else (pw(i, k - 1) * base) % w
        return cache[(i, k)]
    def evalh(qq):
        D = max(sum(e[i] for i in others) for e in qq)
        acc = nmod_poly([], q)
        for e, c in qq.items():
            t = pw('d', D - sum(e[i] for i in others))
            for i in range(5):
                if e[i]:
                    t = (t * pw(i, e[i])) % w
            acc += t * ((c.numerator % q) * pow(c.denominator % q, -1, q) % q)
        return acc % w
    sqf = w.gcd(w.derivative()).degree() == 0
    zero9 = [evalh(f) == 0 for f in F]
    def deriv(qq, i):
        out = {}
        for e, c in qq.items():
            if e[i]:
                e2 = list(e); e2[i] -= 1; out[tuple(e2)] = out.get(tuple(e2), 0) + c * e[i]
        return out
    rows = []
    for j in range(5):
        Ds = [max(sum(e[k] for k in others) for e in deriv(F[j], i)) if deriv(F[j], i) else 0 for i in range(5)]
        mx = max(Ds)
        rows.append([(evalh(deriv(F[j], i)) * pw('d', mx - Ds[i])) % w if deriv(F[j], i) else nmod_poly([], q) for i in range(5)])
    def det(A):
        if len(A) == 1:
            return A[0][0]
        s = nmod_poly([], q)
        for c in range(len(A)):
            if A[0][c] == 0:
                continue
            term = (A[0][c] * det([r[:c] + r[c + 1:] for r in A[1:]])) % w
            s = s + term if c % 2 == 0 else s - term
        return s % w
    J = det(rows)
    jac = J != 0 and w.gcd(J).degree() == 0
    gg = w
    for g in Gs:
        r = evalh(g)
        if r != 0:
            gg = gg.gcd(r)
    print('q=%d: w squarefree %s | 5 stage-9 polys vanish on x(T): %s | Jacobian coprime to w: %s | deg gcd(w, all 13 stage-10 at x(T)) = %d  (%.1fs)'
          % (q, sqf, zero9, jac, gg.degree(), time.time() - t0), flush=True)
