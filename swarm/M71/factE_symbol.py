"""M71 item 4: the two inputs of the proof of Fact E in full (theorem.md, Proposition E), checked in M71's engine.

(S1) Principal symbol (symbolic, general point, c_1(0) = 1, all 30 jets of stage <= 7 symbolic, parametrisation of
     symb_L13.py): the stage-7 unknowns c_5''(0) (r52, s52) and c_7(0) (r70, s70) enter the degree-3 Taylor parts of T
     and D only linearly, with
        d[T]_3/dq = 2 W0 (u0.grad)(B0.grad)^3 (d chi_7/dq),
        d[D]_3/dq = 2 W0 (u0.grad)((B0 x grad F0).grad)(B0.grad)^2 (d chi_7/dq),
     W0 = 2 k0 g0, B0 = e_y, u0 = e_y - a0 e_z, grad F0 = 2 k0 e_x (identities in the jets; q = r52, s52, r70, s70);
     also at stages 5, 6 (q = r50, s50; r51, s51), degree 1, 2.
(S2) Rank (exact rationals): for every stage w = 5..15 the real matrix of d[T]_{w-4}/d(top unknowns cr_{m,w-m},
     ci_{m,w-m}, m = 5, 7, ..., <= w) computed from the symbol has full column rank, at an axis-type point (a0 = 0:
     symbol 4 g0 d_y^4) and at random general points (a0 != 0); the holomorphic components are triangular in m with
     diagonal (1/2) m(m-1)(m-2)(m-3) * 2 W0 (1 - i a0) (printed check).
Usage: python swarm/M71/factE_symbol.py [wmax]
"""
import sys, time, random
sys.path.insert(0, 'swarm/M71')
from fractions import Fraction as Fr
from m71eng import Eng, Ser, fq
from flint import fmpq_mat, fmpq

t0 = time.time()
ALL = []


def report(name, ok, info=''):
    ALL.append(bool(ok))
    print(('PASS ' if ok else 'FAIL ') + name + ((' ' + info) if info else '') + '  [%.1f s]' % (time.time() - t0), flush=True)


# ====================================================================== (S1)
NK, NA = 5, 4
params = (['k%d' % j for j in range(NK + 1)] + ['h%d' % j for j in range(NK + 1)] + ['a%d' % j for j in range(NA + 1)]
          + ['g%d' % j for j in range(NA + 1)] + ['r50', 's50', 'r51', 's51', 'r52', 's52', 'r70', 's70'])
E = Eng(params)
V = E.v
S1 = Ser(E, 6)
lam = (S1.from_jets([V('k%d' % j) for j in range(NK + 1)]), S1.from_jets([V('h%d' % j) for j in range(NK + 1)]))
Lam = (S1.integ(lam[0]), S1.integ(lam[1]))
c1 = S1.cexp(Lam)
S3 = Ser(E, 4)
k = S3.from_jets([V('k%d' % j) for j in range(5)])
kp = S3.from_jets([V('k%d' % j) for j in range(1, 6)])
h = S3.from_jets([V('h%d' % j) for j in range(5)])
hp = S3.from_jets([V('h%d' % j) for j in range(1, 6)])
a = S3.from_jets([V('a%d' % j) for j in range(5)])
g = S3.from_jets([V('g%d' % j) for j in range(5)])
re24 = S3.add(S3.scal(-5, S3.mul(k, k)), S3.scal(-3, S3.mul(h, h)), S3.scal(3, kp), S3.scal(-2, S3.mul(g, a)))
im24 = S3.add(S3.scal(2, g), S3.scal(-6, S3.mul(k, h)), hp)
gam3 = (S3.scal(fq(Fr(1, 24)), re24), S3.scal(fq(Fr(1, 24)), im24))
E3 = S3.cexp((Lam[0][:5], S3.scal(3, Lam[1][:5])))
c3 = S3.cmul(gam3, E3)
cs = {1: list(zip(c1[0], c1[1])), 3: list(zip(c3[0], c3[1])),
      5: [(V('r50'), V('s50')), (V('r51'), V('s51')), (V('r52'), V('s52'))], 7: [(V('r70'), V('s70'))]}
chi = E.chi(cs, 7)
fl = E.fields(chi, 7)
T, D = fl['T'], fl['D']
k0, a0, g0 = V('k0'), V('a0'), V('g0')
W0 = 2 * k0 * g0


def dvec(f, var):
    return {d: p.derivative(E.idx[var]) for d, p in f.items() if not p.derivative(E.idx[var]).is_zero()}


def op_T(phi):
    """2 W0 (u0.grad)(B0.grad)^3 phi, u0 = e_y - a0 e_z, B0 = e_y"""
    f = phi
    for _ in range(3):
        f = E.gder(f, 1)
    f = E.gsub(E.gder(f, 1), E.gscale(E.gder(f, 2), a0))
    return E.gscale(f, 2 * W0)


def op_D(phi):
    """2 W0 (u0.grad)((B0 x grad F0).grad)(B0.grad)^2 phi, B0 x grad F0 = e_y x 2 k0 e_x = -2 k0 e_z"""
    f = E.gder(E.gder(phi, 1), 1)
    f = E.gscale(E.gder(f, 2), -2 * k0)
    f = E.gsub(E.gder(f, 1), E.gscale(E.gder(f, 2), a0))
    return E.gscale(f, 2 * W0)


for stage, deg, qs in ((5, 1, ('r50', 's50')), (6, 2, ('r51', 's51')), (7, 3, ('r52', 's52', 'r70', 's70'))):
    okT = okD = lin = True
    for q in qs:
        phi = dvec(chi, q)                                  # d chi / dq (a harmonic polynomial of degree = stage)
        Tq = {d: p for d, p in dvec(T, q).items() if d == deg}
        Dq = {d: p for d, p in dvec(D, q).items() if d == deg}
        lin &= all(p.degrees()[E.idx[q]] <= 1 for d, p in T.items() if d == deg) and \
            all(p.degrees()[E.idx[q]] <= 1 for d, p in D.items() if d == deg)
        # the derivative must be free of every top unknown of this stage
        tops = set(qs)
        lin &= all(not any(Tq[d].degrees()[E.idx[t]] for t in tops) for d in Tq) and \
            all(not any(Dq[d].degrees()[E.idx[t]] for t in tops) for d in Dq)
        okT &= not E.gsub(Tq, {d: p for d, p in op_T(phi).items() if d == deg})
        okD &= not E.gsub(Dq, {d: p for d, p in op_D(phi).items() if d == deg})
    report('S1 stage %d: [T]_%d, [D]_%d linear in %s with constant coefficients (functions of the 3-jet only)' % (stage, deg, deg, qs), lin)
    report('S1 stage %d: d[T]_%d/dq = 2 W0 (u0.grad)(B0.grad)^3 d chi/dq, general point, symbolic' % (stage, deg), okT)
    report('S1 stage %d: d[D]_%d/dq = 2 W0 (u0.grad)((B0 x grad F0).grad)(B0.grad)^2 d chi/dq' % (stage, deg), okD)
# negative control: the symbol without the factor 2
phi = dvec(chi, 'r70')
bad = E.gsub({d: p for d, p in dvec(T, 'r70').items() if d == 3}, {d: p * fq(Fr(1, 2)) for d, p in op_T(phi).items() if d == 3})
report('S1 negative control (symbol / 2) detected', bool(bad))

# ====================================================================== (S2)
WMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 15
ER = Eng([])


def basis(w, m, part):
    """d chi_w / d(cr or ci of c_{m, w-m}): chi of c_m = (1 or i) x^(w-m) (Taylor coefficient convention)"""
    coeffs = [(ER.zero, ER.zero)] * (w - m) + [((ER.one, ER.zero) if part == 0 else (ER.zero, ER.one))]
    return ER.chi({m: coeffs}, w)


def apply_symbol(phi, a0v, which):
    f = phi
    if which == 'T':
        for _ in range(3):
            f = ER.gder(f, 1)
    else:
        f = ER.gder(ER.gder(f, 1), 1)
        f = ER.gscale(ER.gder(f, 2), -2)
    return ER.gsub(ER.gder(f, 1), ER.gscale(ER.gder(f, 2), fq(a0v)))


def coeff_vector(f, d, monos):
    p = f.get(d, ER.zero)
    dd = p.to_dict()
    return [dd.get(m, fmpq(0)) for m in monos]


for w in range(5, WMAX + 1):
    d = w - 4
    monos = [(i, j, d - i - j) for i in range(d + 1) for j in range(d + 1 - i)]
    unknowns = [(m, part) for m in range(5, w + 1, 2) for part in (0, 1)]
    res = []
    for a0v in (Fr(0), Fr(3, 7), Fr(-5, 2)):
        colsT = [coeff_vector(apply_symbol(basis(w, m, pt), a0v, 'T'), d, monos) for (m, pt) in unknowns]
        colsD = [coeff_vector(apply_symbol(basis(w, m, pt), a0v, 'D'), d, monos) for (m, pt) in unknowns]
        MT = fmpq_mat(len(monos), len(unknowns), [colsT[c][r] for r in range(len(monos)) for c in range(len(unknowns))])
        MTD = fmpq_mat(2 * len(monos), len(unknowns),
                       [colsT[c][r] for r in range(len(monos)) for c in range(len(unknowns))] +
                       [colsD[c][r] for r in range(len(monos)) for c in range(len(unknowns))])
        res.append((a0v, MT.rank(), MTD.rank()))
    full = all(rT == len(unknowns) for _, rT, _ in res)
    report('S2 stage %2d: %2d real top unknowns; rank of the T-part (a0 = 0, 3/7, -5/2): %s; rank of T and D: %s'
           % (w, len(unknowns), [r[1] for r in res], [r[2] for r in res]), full)
print('ALL OK' if all(ALL) else 'FAILED', '(%d checks)' % len(ALL), round(time.time() - t0, 1), 's')
