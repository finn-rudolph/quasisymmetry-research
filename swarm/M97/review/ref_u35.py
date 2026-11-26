"""Referee of M97: U35 re-derived without M94's closed form of k(g).  At random points (y_lo, h, s) over F_p (levels
3-5 and h, s random; g symbolic), M40's stage-9 rows give A(g) = d(rows)/d(y_hi) on the 14 non-free coordinates of
levels 6-8 (free: e7_4, e8_0, e8_2, e8_5, e8_6, 68342c39).  Linear algebra mod p finds the vector v(g) = v0 + g v1 with
A(g) v(g) = O(g^2) (v0 spans ker A(0), e7_1-component 1; v1 with e7_1-component 0), compares it with M94's
k(g) = k0 + g (-30 k1 / kappa_6 + 3 h e8_3), and evaluates kappa_6 dR . v(g) mod g^2 for the stage-10 rows read by
F1..F4 and F5, against M97's table (u35.py): F1, F2: 0; F3: 1200 g P3; F4: -4800 (h + 2s) g P3; x^3 z^3: 400 g P3;
x^3 y^2 z: 3600 g P5 (P3, P5 as in u35b.py).  Rows from M40's engine (the same engine as u35.py; a third prime);
the kernel vector and the derivative are computed here independently of u35.py and ref_kg.py.
usage: swarm/sw run M97 swarm/M97/review/ref_u35.py P NPOINTS SEED
Last updated 2026-11-26 14:47 by the referee of M97 (Claude Opus 5.5)
"""
import os, sys, time, random
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M40'))
from m40_engine import Model
from flint import nmod_mat

p, NPT, SEED = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
t0 = time.time()
M = Model(p, 10, verbose=False)
B = M.build(0, 0, 0, params={'hh': (1, 0, 0), 'gg': (0, 1, 0), 'ss': (0, 0, 1)}, verbose=False)
assert M.validate(B, verbose=False)
ctx, names = B['ctx'], list(B['ctx'].names())
nv = len(names)
ix = {n: i for i, n in enumerate(names)}
lev = lambda n: int(n[1]) if n[0] == 'e' else None
rows9 = [f for st, mon, f in B['inv'] if st <= 9]
rows10 = {tuple(int(x) for x in mon): f for st, mon, f in B['inv'] if st == 10}
print('M40 Model(%d, 10): %d names; %d stage<=9 rows, %d stage-10 rows (%.1fs)'
      % (p, nv, len(rows9), len(rows10), time.time() - t0), flush=True)
FREE = ['e7_4', 'e8_0', 'e8_2', 'e8_5', 'e8_6']
HI = [n for n in names if lev(n) in (6, 7, 8)]
NF = [n for n in HI if n not in FREE]
LO = [n for n in names if lev(n) in (3, 4, 5)]
L9 = [n for n in names if lev(n) == 9]
assert len(NF) == 14, NF
R3 = rows10[(3, 0, 3)]
FUN = {'F1': rows10[(1, 0, 5)], 'F2': rows10[(1, 1, 4)], 'F3': None, 'F4': None,
       'x3z3': R3, 'x3y2z': rows10[(3, 2, 1)], 'x5z': rows10[(5, 0, 1)]}
rnd = random.Random(SEED)
inv = lambda a: pow(a % p, -1, p)


def const(c):
    return ctx.from_dict({(0,) * nv: c % p}) if c % p else ctx.from_dict({})


def gpoly_coeffs(f):
    """f a polynomial in gg only -> {power: coefficient}"""
    out = {}
    for m, c in f.to_dict().items():
        assert all(e == 0 for j, e in enumerate(m) if j != ix['gg']), 'not a polynomial in g alone'
        out[m[ix['gg']]] = int(c)
    return out


def mat(entries, nr, nc):
    M_ = nmod_mat(nr, nc, p)
    for (i, j), v in entries.items():
        M_[i, j] = v % p
    return M_


bad = 0
for pt in range(NPT):
    val = {n: rnd.randrange(p) for n in LO + L9 + ['hh', 'ss']}
    h, s = val['hh'], val['ss']
    sub = [const(val[n]) if n in val else g for n, g in zip(names, ctx.gens())]
    ev = lambda f: f.compose(*sub)
    # A(g) on the 14 non-free columns, and a check that the free columns are zero and rows are affine in y_hi
    A0, A1, freecol, nonaff = {}, {}, 0, 0
    for r, f in enumerate(rows9):
        fe = ev(f)
        for m in fe.monoms():
            if sum(m[ix[n]] for n in HI) > 1:
                nonaff += 1
        for c, n in enumerate(HI):
            d = fe.derivative(ix[n])
            if d.is_zero():
                continue
            zsub = [const(0) if (lev(nm) in (6, 7, 8)) else g for nm, g in zip(names, ctx.gens())]
            d = d.compose(*zsub)
            gc = gpoly_coeffs(d)
            if n in FREE:
                freecol += any(gc.values())
                continue
            j = NF.index(n)
            if gc.get(0):
                A0[(r, j)] = gc[0]
            if gc.get(1):
                A1[(r, j)] = gc[1]
    nonaff10 = 0
    for mon, f in rows10.items():
        for m in ev(f).monoms():
            if sum(m[ix[n]] for n in HI) > 1:
                nonaff10 += 1
    nonaff += nonaff10
    MA0, MA1 = mat(A0, len(rows9), 14), mat(A1, len(rows9), 14)
    rk = MA0.rank()
    # kernel of A0 via rref of the transpose-free method: solve A0 x = 0
    R_, rank_ = MA0.rref()
    piv = []
    for i in range(rank_):
        for j in range(14):
            if int(R_[i, j]):
                piv.append(j); break
    freevars = [j for j in range(14) if j not in piv]
    ker = []
    for fj in freevars:
        x = [0] * 14
        x[fj] = 1
        for i, pj in enumerate(piv):
            x[pj] = (-int(R_[i, fj])) % p
        ker.append(x)
    assert len(ker) == 1, 'ker A0 has dimension %d' % len(ker)
    v0 = ker[0]
    j71 = NF.index('e7_1')
    assert v0[j71], 'k0 has no e7_1 component'
    v0 = [x * inv(v0[j71]) % p for x in v0]
    # A0 v1 = -A1 v0: augmented system
    rhs = MA1 * mat({(j, 0): v0[j] for j in range(14)}, 14, 1)
    aug = nmod_mat(len(rows9), 15, p)
    for i in range(len(rows9)):
        for j in range(14):
            aug[i, j] = MA0[i, j]
        aug[i, 14] = (-int(rhs[i, 0])) % p
    Ra, ra = aug.rref()
    assert ra == rank_, 'A1 v0 not in the image of A0: no O(g^2) kernel vector'
    v1 = [0] * 14
    for i in range(ra):
        pj = next(j for j in range(15) if int(Ra[i, j]))
        assert pj < 14
        v1[pj] = int(Ra[i, 14])
    v1 = [(x - v1[j71] * y) % p for x, y in zip(v1, v0)]          # e7_1-component 0
    # M94's closed form
    e = lambda n: val[n]
    Lq = (2 * e('e3_3') + h * h) % p
    kap = (-120 * (3 * e('e3_0') - e('e3_2') + 2 * (h - s) * e('e3_3') + h * h * (h - s))) % p
    c83 = (72 * e('e3_0') * h - 72 * e('e3_0') * s + 12 * e('e3_2') * h + 24 * e('e3_3') ** 2 + 48 * e('e3_3') * h ** 2
           - 12 * e('e4_4') + 18 * h ** 4 - 5 * h ** 2) * inv(2) % p
    k0 = {'e7_1': 1, 'e8_3': -(6 * e('e3_3') + 3 * h * h)}
    k1 = {'e6_2': 1, 'e7_2': -5 * inv(2) * Lq, 'e8_3': c83, 'e8_4': 5 * inv(2) * Lq * Lq}
    w1 = {n: -30 * c * inv(kap) for n, c in k1.items()}
    w1['e8_3'] = w1.get('e8_3', 0) + 3 * h
    ok0 = all(v0[j] == k0.get(n, 0) % p for j, n in enumerate(NF))
    ok1 = all(v1[j] == w1.get(n, 0) % p for j, n in enumerate(NF))
    P3 = (e('e3_1') * h ** 2 + 5 * e('e3_2') * h ** 2 - 4 * e('e3_2') * h * s + h ** 2 * s + 24 * e('e3_0') * s ** 2
          + 24 * e('e3_0') * e('e3_3') + 2 * e('e3_1') * e('e3_3') + 10 * e('e3_2') * e('e3_3') + 2 * e('e3_3') * h
          + 4 * e('e4_4') * h + 4 * e('e4_4') * s - 3 * e('e4_1') + e('e4_3')) % p
    P5 = (h ** 5 - h ** 4 * s + 4 * e('e3_3') * h ** 3 - 4 * e('e3_3') * h ** 2 * s + 4 * e('e3_3') ** 2 * h
          + 6 * e('e3_0') * h ** 2 - 2 * e('e3_2') * h ** 2 - h ** 3 - 4 * e('e3_3') ** 2 * s + 12 * e('e3_0') * e('e3_3')
          - 4 * e('e3_2') * e('e3_3') - 2 * e('e3_3') * h - e('e4_0') + e('e4_1')) % p
    pred = {'F1': (0, 0), 'F2': (0, 0), 'F3': (0, 1200 * P3), 'F4': (0, -4800 * (h + 2 * s) * P3),
            'x3z3': (0, 400 * P3), 'x3y2z': (0, 3600 * P5), 'x5z': (7 * inv(5) * kap * kap, None)}
    grads = {}
    for lab, f in FUN.items():
        if f is None:
            continue
        fe = ev(f)
        gr = []
        for n in NF:
            d = fe.derivative(ix[n])
            if d.is_zero():
                gr.append({}); continue
            zsub = [const(0) if (lev(nm) in (6, 7, 8)) else g for nm, g in zip(names, ctx.gens())]
            gr.append(gpoly_coeffs(d.compose(*zsub)))
        grads[lab] = gr
    # F3 = 3 R3 + [x y^2 z^3], F4 = [x^3 y z^2] + [x y^3 z^2] - 12 (h + 2s) R3
    for lab, combo in (('F3', [((1, 2, 3), 1), ((3, 0, 3), 3)]),
                       ('F4', [((3, 1, 2), 1), ((1, 3, 2), 1), ((3, 0, 3), -12 * (h + 2 * s))])):
        tot = None
        for mon, c in combo:
            fe = ev(rows10[mon])
            gr = []
            for n in NF:
                d = fe.derivative(ix[n])
                zsub = [const(0) if (lev(nm) in (6, 7, 8)) else g for nm, g in zip(names, ctx.gens())]
                gr.append(gpoly_coeffs(d.compose(*zsub)) if not d.is_zero() else {})
            gr = [{k: c * x[k] % p for k in x} for x in gr]
            tot = gr if tot is None else [{k: (x.get(k, 0) + y.get(k, 0)) % p for k in set(x) | set(y)} for x, y in zip(tot, gr)]
        grads[lab] = tot
    line = []
    for lab in ('F1', 'F2', 'F3', 'F4', 'x3z3', 'x3y2z', 'x5z'):
        gr = grads[lab]
        c0 = sum(gr[j].get(0, 0) * v0[j] for j in range(14)) * kap % p
        c1 = sum(gr[j].get(1, 0) * v0[j] + gr[j].get(0, 0) * v1[j] for j in range(14)) * kap % p
        e0, e1 = pred[lab]
        good = c0 == e0 % p and (e1 is None or c1 == e1 % p)
        bad += not good
        line.append('%s %s' % (lab, 'ok' if good else 'MISMATCH (g^0 %d vs %d, g^1 %d vs %s)' % (c0, e0 % p, c1, e1)))
    print('point %d: rank A(0) = %d, non-zero entries in the 5 free columns (not used: the slice free = 0, as 68342c39): %d, terms of degree >= 2 in levels 6-8 (stage-9 and stage-10 rows): %d; v0 = k0: %s; v1 = -30 k1/kappa_6 '
          '+ 3h e8_3: %s; kappa_6 dR.v(g) mod g^2: %s' % (pt, rk, freecol, nonaff, ok0, ok1, ', '.join(line)), flush=True)
    bad += (not ok0) + (not ok1) + (nonaff > 0)
print('%s (%.1fs)' % ('ALL AGREE' if not bad else '%d DISAGREEMENTS' % bad, time.time() - t0), flush=True)
sys.exit(0 if not bad else 3)
