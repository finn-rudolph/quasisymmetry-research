"""M43: local expansion of the stage-9 core at the boundary orbit O* at a rational parameter point p (exact over Q).
Chart nr2 = 1 of P(1, B), B = (2,4,1,3,2): sigma = 1/nr2, S1 = s1/nr2^2, S2 = s2/nr2^4, N3 = nr3/nr2^3, I2 = ni2/nr2^2;
Phi_j = sigma^{d_j} f_j(x(sigma, S)) (d_j = B-degree).  O*(p) = (sigma, S1, S2, N3, I2) = (0, -32/g0, 0, 0, 32/g0).
Frame: S2 = a, I2 = 32/g0 + b, S1 = -32/g0 + k1 a + k2 b + u1, N3 = u3 ((k1, 1, 0, 0), (k2, 0, 0, 1) span ker J0).
The two image rows are solved for (u1, u3) as power series in (sigma, a, b) (Newton, exact), truncated at total
degree T; the three cokernel combinations psi_i = c_i . Phi are returned as dicts {(k, l, m): Fraction} for
sigma^k a^l b^m.  usage (library): local(pt, T) -> dict with psi, u1, u3, frame data."""
import sys, os
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'M42'))
from m42lib import load_sym, specialise, X
from flint import fmpq_mpoly_ctx, Ordering, fmpq, fmpq_mat

B = (2, 4, 1, 3, 2)
_SYM = None
CT = fmpq_mpoly_ctx.get(['sg', 'a', 'b', 'u1', 'u3'], Ordering.degrevlex)
SG, A_, B_, U1, U3 = CT.gens()


def sym():
    global _SYM
    if _SYM is None:
        _SYM = load_sym()
    return _SYM


def fq(c):
    return fmpq(c.numerator, c.denominator)


def trunc(f, T):
    return CT.from_dict({m: c for m, c in f.to_dict().items() if sum(m) <= T})


def mul_t(f, g, T):
    return trunc(f * g, T)


def pow_t(f, e, T, cache):
    if e in cache:
        return cache[e]
    r = cache.get(0) or CT.from_dict({(0,) * 5: 1})
    cache[0] = r
    k = max(cache)
    r = cache[k]
    while k < e:
        r = mul_t(r, f, T); k += 1; cache[k] = r
    return cache[e]


def local(pt, T, frame=None, cache=True):
    import pickle
    pt = tuple(Fraction(v) for v in pt)
    cpath = os.path.join(HERE, 'runs', 'cache', 'ostar_%s_T%d.pkl' % ('_'.join(str(v).replace('/', 'o').replace('-', 'm') for v in pt), T))
    if cache and os.path.exists(cpath):
        return pickle.load(open(cpath, 'rb'))
    res = _local(pt, T)
    if cache:
        os.makedirs(os.path.dirname(cpath), exist_ok=True)
        pickle.dump({k: v for k, v in res.items() if k in ('psi', 'C', 'rows', 'rank', 'k')}, open(cpath, 'wb'))
    return res


def _local(pt, T):
    spec = specialise(sym(), pt)
    g0 = pt[1]
    s1s, i2s = Fraction(-32) / g0, Fraction(32) / g0
    # B-faces Jacobian at O* -> kernel frame
    tops = []
    for q in spec:
        m = max(sum(w * e for w, e in zip(B, ee)) for ee in q)
        tops.append(m)
    # linear parts of the B-faces in (S1, S2, N3, I2) at O*
    def lin_face(q, m):
        row = [Fraction(0)] * 4
        for e, c in q.items():
            if sum(w * x for w, x in zip(B, e)) != m:
                continue
            # derivative of S1^e0 S2^e1 N3^e3 I2^e4 at (s1s, 0, 0, i2s)
            ex = (e[0], e[1], e[3], e[4]); val0 = (s1s, Fraction(0), Fraction(0), i2s)
            for k in range(4):
                if ex[k] == 0:
                    continue
                t = c * ex[k]
                ok = True
                for j in range(4):
                    pw = ex[j] - (1 if j == k else 0)
                    if pw > 0 and val0[j] == 0:
                        ok = False; break
                    t *= val0[j] ** pw if pw > 0 else 1
                if ok:
                    row[k] += t
        return row
    J0 = [lin_face(q, m) for q, m in zip(spec, tops)]
    Jm = fmpq_mat([[fq(v) for v in r] for r in J0])
    # kernel vectors with S2 = 1 resp. I2 = 1 (solve for S1, N3 from two independent rows)
    rows = None
    for i in range(5):
        for j in range(i + 1, 5):
            M2 = fmpq_mat([[fq(J0[i][0]), fq(J0[i][2])], [fq(J0[j][0]), fq(J0[j][2])]])
            if M2.det() != 0:
                rows = (i, j); break
        if rows:
            break
    i, j = rows
    M2 = fmpq_mat([[fq(J0[i][0]), fq(J0[i][2])], [fq(J0[j][0]), fq(J0[j][2])]])
    M2i = M2.inv()
    def kern(col):
        rhs = fmpq_mat([[-fq(J0[i][col])], [-fq(J0[j][col])]])
        s = M2i * rhs
        return s[0, 0], s[1, 0]
    k1, n1 = kern(1); k2, n2 = kern(3)
    assert n1 == 0 and n2 == 0, 'kernel not in the expected form'
    rank = Jm.rank()
    # left kernel (cokernel) basis: solve c^T J0 = 0
    JT = Jm.transpose()
    rr, rkk = JT.rref()
    # nullspace of JT (4x5): free columns
    piv = []
    r = 0
    for col in range(5):
        if r < rkk and rr[r, col] != 0:
            piv.append(col); r += 1
    free = [c for c in range(5) if c not in piv]
    C = []
    for fcol in free:
        v = [fmpq(0)] * 5
        v[fcol] = fmpq(1)
        for ri, pc in enumerate(piv):
            v[pc] = -rr[ri, fcol]
        C.append(v)
    # Phi_j in the frame, truncated
    S1 = CT.from_dict({(0,) * 5: fq(s1s)}) + k1 * A_ + k2 * B_ + U1
    I2 = CT.from_dict({(0,) * 5: fq(i2s)}) + B_
    c1, c2 = {}, {}
    Phi = []
    for q, m in zip(spec, tops):
        acc = CT.from_dict({})
        for e, c in q.items():
            ks = m - sum(w * x for w, x in zip(B, e))          # sigma power
            deg_local = ks + e[1] + e[3]
            if deg_local > T:
                continue
            t = pow_t(S1, e[0], T, c1)
            t = mul_t(t, pow_t(I2, e[4], T, c2), T)
            mono = CT.from_dict({(ks, e[1], 0, 0, e[3]): fq(c)})
            acc += mul_t(t, mono, T)
        Phi.append(trunc(acc, T))
    # Newton for (u1, u3) from rows i, j: linear part in (u1, u3) is M2
    u1 = CT.from_dict({}); u3 = CT.from_dict({})
    for it in range(T + 2):
        sub = [SG, A_, B_, u1, u3]
        ri = trunc(Phi[i].compose(*sub), T); rj = trunc(Phi[j].compose(*sub), T)
        if ri.is_zero() and rj.is_zero():
            break
        du1 = M2i[0, 0] * ri + M2i[0, 1] * rj
        du3 = M2i[1, 0] * ri + M2i[1, 1] * rj
        u1 = trunc(u1 - du1, T); u3 = trunc(u3 - du3, T)
    sub = [SG, A_, B_, u1, u3]
    res = [trunc(Phi[r].compose(*sub), T) for r in (i, j)]
    assert all(x.is_zero() for x in res), 'Newton did not converge'
    psi = []
    for c in C:
        acc = CT.from_dict({})
        for jj in range(5):
            if c[jj] != 0:
                acc += c[jj] * trunc(Phi[jj].compose(*sub), T)
        acc = trunc(acc, T)
        psi.append({(int(mm[0]), int(mm[1]), int(mm[2])): Fraction(int(v.p), int(v.q)) for mm, v in acc.to_dict().items()})
    return {'psi': psi, 'C': [[Fraction(int(x.p), int(x.q)) for x in c] for c in C], 'rows': rows, 'rank': rank,
            'k': (k1, k2), 'u1': u1, 'u3': u3, 'Phi': Phi}


def wparts(d, w):
    out = {}
    for m, c in d.items():
        k = sum(a * b for a, b in zip(w, m))
        out.setdefault(k, {})[m] = c
    return dict(sorted(out.items()))


if __name__ == '__main__':
    import time
    t0 = time.time()
    pt = tuple(Fraction(v) for v in (sys.argv[1] if len(sys.argv) > 1 else '1,-2,3/2').split(','))
    T = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    L = local(pt, T)
    print('p', [str(v) for v in pt], 'T', T, 'rank J0', L['rank'], 'image rows', L['rows'], 'cokernel', L['C'], '%.1fs' % (time.time() - t0))
    for i, ps in enumerate(L['psi']):
        wp = wparts(ps, (2, 1, 1))
        lo = min(wp) if wp else None
        print('psi_%d: %d terms, lowest (2,1,1)-weight %s: %s' % (i + 1, len(ps), lo, {m: str(c) for m, c in list(wp.get(lo, {}).items())[:8]}))
