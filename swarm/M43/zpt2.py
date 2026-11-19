"""M43 (zpt2: rank-2 version, see the end): local test at a boundary point z (nr2 = 1 chart, rational) where the B-face Jacobian J0 has rank 3 (z on a
curve of V(in_B F)): frame Y = z + u k + v (k spans ker J0, v = 3 pivot coordinates solved from 3 image rows by Newton
in (sigma, u)); the two cokernel combinations psi_1, psi_2 (left kernel of J0); psi_i(0, u) must vanish (z on a
boundary curve); R_i = psi_i / sigma; Delta = det d(R_1, R_2)/d(sigma, u) at 0.  If R(0, 0) = 0 for all p and
Delta(p0) != 0, no affine point of X9 is near z for p near p0 (multiplicity-1 argument, theorem.md Sec. 3).
Exact at rational p.  usage: zpt.py h,g,s zS1,zS2,zN3,zI2 [T=6]"""
import sys, os, time
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'M42'))
from m42lib import load_sym, specialise
from flint import fmpq_mpoly_ctx, Ordering, fmpq, fmpq_mat

B = (2, 4, 1, 3, 2)
CT = fmpq_mpoly_ctx.get(['sg', 'a', 'b', 'v1', 'v2'], Ordering.degrevlex)
SG, A_, B_, V1, V2 = CT.gens()


def fq(c):
    return fmpq(c.numerator, c.denominator)


def trunc(f, T):
    return CT.from_dict({m: c for m, c in f.to_dict().items() if sum(m) <= T})


def run(pt, z, T=6):
    spec = specialise(load_sym(), pt)
    tops = [max(sum(w * e for w, e in zip(B, ee)) for ee in q) for q in spec]
    Yi = (0, 1, 3, 4)            # exponent slots of S1, S2, N3, I2 in e = (s1, s2, nr2, nr3, ni2)
    def val(q, m, k, diff=None):
        """B-layer k of q at Y = z (diff: index of a Y-derivative)"""
        s = Fraction(0)
        for e, c in q.items():
            if m - sum(w * x for w, x in zip(B, e)) != k:
                continue
            ex = [e[i] for i in Yi]
            t = c
            if diff is not None:
                if ex[diff] == 0:
                    continue
                t *= ex[diff]; ex[diff] -= 1
            for j in range(4):
                if ex[j]:
                    t *= z[j] ** ex[j]
            s += t
        return s
    L0z = [val(q, m, 0) for q, m in zip(spec, tops)]
    assert all(v == 0 for v in L0z), ('z is not a zero of the B-faces', L0z)
    J0 = fmpq_mat([[fq(val(q, m, 0, d)) for d in range(4)] for q, m in zip(spec, tops)])
    rk = J0.rank()
    assert rk == 2, ('rank J0 =', rk)
    # kernel vector k
    R, r = J0.rref()
    piv = []; row = 0
    for c in range(4):
        if row < r and R[row, c] != 0:
            piv.append(c); row += 1
    frees = [c for c in range(4) if c not in piv]
    K = []
    for free in frees:
        k = [fmpq(0)] * 4; k[free] = fmpq(1)
        for ri, pc in enumerate(piv):
            k[pc] = -R[ri, free]
        K.append(k)
    # left kernel (2 vectors)
    RT, rT = J0.transpose().rref()
    pv = []; row = 0
    for c in range(5):
        if row < rT and RT[row, c] != 0:
            pv.append(c); row += 1
    Cs = []
    for fc in [c for c in range(5) if c not in pv]:
        v = [fmpq(0)] * 5; v[fc] = fmpq(1)
        for ri, pc in enumerate(pv):
            v[pc] = -RT[ri, fc]
        Cs.append(v)
    # image rows: 3 rows independent on the pivot columns piv
    rows = None
    from itertools import combinations
    for rr in combinations(range(5), 2):
        M3 = fmpq_mat([[J0[i, c] for c in piv] for i in rr])
        if M3.det() != 0:
            rows = rr; break
    M3 = fmpq_mat([[J0[i, c] for c in piv] for i in rows]); M3i = M3.inv()
    # Y in the frame: Y_c = z_c + u k_c + v_j (c = piv[j]); Y_free = z_free + u k_free (k_free = 1)
    vs = [V1, V2]
    Yexpr = []
    for c in range(4):
        e = CT.from_dict({(0,) * 5: fq(z[c])}) + K[0][c] * A_ + K[1][c] * B_
        if c in piv:
            e += vs[piv.index(c)]
        Yexpr.append(e)
    Phi = []
    for q, m in zip(spec, tops):
        acc = CT.from_dict({})
        cache = {}
        for e, c in q.items():
            ks = m - sum(w * x for w, x in zip(B, e))
            if ks > T:
                continue
            term = CT.from_dict({(ks, 0, 0, 0, 0): fq(c)})
            for j, slot in enumerate(Yi):
                ex = e[slot]
                if ex:
                    key = (j, ex)
                    if key not in cache:
                        cache[key] = trunc(Yexpr[j] ** ex, T)
                    term = trunc(term * cache[key], T)
            acc += term
        Phi.append(trunc(acc, T))
    v = [CT.from_dict({})] * 2
    for it in range(T + 3):
        sub = [SG, A_, B_] + v
        res = [trunc(Phi[i].compose(*sub), T) for i in rows]
        if all(x.is_zero() for x in res):
            break
        v = [trunc(v[i] - sum((M3i[i, j] * res[j] for j in range(2)), CT.from_dict({})), T) for i in range(2)]
    sub = [SG, A_, B_] + v
    assert all(trunc(Phi[i].compose(*sub), T).is_zero() for i in rows)
    psi = []
    for cvec in Cs:
        acc = CT.from_dict({})
        for j in range(5):
            if cvec[j] != 0:
                acc += cvec[j] * trunc(Phi[j].compose(*sub), T)
        psi.append({(int(mm[0]), int(mm[1]), int(mm[2])): Fraction(int(x.p), int(x.q)) for mm, x in trunc(acc, T).to_dict().items()})
    return psi, K, rows


if __name__ == '__main__':
    import sympy as sp
    t0 = time.time()
    pt = tuple(Fraction(v) for v in sys.argv[1].split(','))
    z = [Fraction(v) for v in sys.argv[2].split(',')]
    T = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    psi, K, rows = run(pt, z, T)
    sg, a, b = sp.symbols('sigma a b')
    def wpart(d, w):
        return sp.expand(sp.Add(*[sp.Rational(c.numerator, c.denominator) * sg**k * a**l * b**m for (k, l, m), c in d.items() if 2 * k + l + m == w]))
    lows = [min(2 * k + l + m for (k, l, m) in d) for d in psi]
    print('p', [str(v) for v in pt], 'z', [str(v) for v in z], 'kernel', [[str(x) for x in k] for k in K], 'rows', rows, 'lowest (2,1,1)-weights', lows)
    ini = [wpart(d, w) for d, w in zip(psi, lows)]
    for i, f in enumerate(ini):
        print('   psi_%d^(%d) = %s' % (i + 1, lows[i], sp.factor(f) if len(str(f)) < 400 else '%d chars' % len(str(f))))
    G = sp.groebner([f.subs(sg, 1) for f in ini], a, b, order='lex')
    print('   GB of the three initial forms at sigma = 1:', [sp.factor(x) for x in G.exprs], ' %.1fs' % (time.time() - t0))
