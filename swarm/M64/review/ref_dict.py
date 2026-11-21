"""Referee of M64: independent check of M64's dictionary (result.md Sec. 1.3-1.4: the row rule (4) with the jet-side
columns of M63 / X39 and the constant change of basis of Sec. 1.2).  Shares no code with qexp, m64lib, dict.py or
dict2.py.

Line side: e50 (swarm/M50/e50.py, M50's independently written exporter) raw T, D rows at a RATIONAL parameter point,
then this script's own c-jet elimination: at each stage w the top c-jets are solved from a chosen set of rows by
Gauss-Jordan over Q (mode 'qexp': qexp's pivot labels as logged in M64's runs/dict_L1x.txt; mode 'alt': another
invertible set, chosen greedily from the end of the label list).
Rule side: sympy.  For a jet-side column Phi (M40 frame X, Y, Z; Z = axis), E is the polynomial of degree w-3 (all
monomials with even Y+Z degree) solving Delta E = d_Z Phi, [X^(w-3)] E = 0 and [m(lab)] E = 0 for every c-jet pivot
label lab, where m(T[i,j,k]) = X^i Y^k Z^(j+1), m(D[i,j,k]) = X^i Y^(k+1) Z^j; the predicted rows are
T[i,j,k] = (-1)^k (j+1) W0 [X^i Y^k Z^(j+1)] E,  D[i,j,k] = (-1)^k 2 W0 (k+1) [X^i Y^(k+1) Z^j] E, W0 = W(0) read
from e50.  The system is solved as a linear system (no Dirichlet formula, no harmonic basis).
Checked, for every remaining row of every stage (zeros included):
 (A) the columns of a_n, ni_n, s_(n-1) (n = w-3) against the rule applied to -G/(n+1), (2SB-SH-G)/(n+1),
     -2(SH-SB)/(n(n+1)), with G = 8 s kap Re zeta^N Z, SH = 8 (2h+s) kap Re zeta^N Z, SB = -g kap X^N Z
     (N = w-5, kap = (w-2)(w-3)(w-4));
 (B) the column of nr_n on the rows reading Z^1 (T[.,0,.], D[.,1,.]) against -rule(8 h (w-3)(w-4)(w-5) Im zeta^(w-6) Z^2),
     and at w = 10 on all rows against -rule(K) - (n+1)(h+s)(col ni - col a) + (h+s) sig_n col s with M63's full
     K column (M63 result.md Sec. 4: (-1344 q + alpha) Re zeta^5 - 2688 h(h+2s) X^5 + 13440 h(h+2s) X Y^4 at Z,
     1680 h Im zeta^4 at Z^2; q = 2 nr2), sig_n = C(n-1,2) - 1 + n(n+1)/2;
 (C) (mode qexp) X0 = (w-3)[(w-4) s d/ds_(w-5) - 2h d/da_(w-4) - s d/dni_(w-4)] on the rows reading Z^2
     (T[.,1,.], D[.,2,.]) against rule((8/3) h s (w-3)(w-4)(w-5)(w-6) Re zeta^(w-7) Z^3).
Negative control (environment NEG=1): SB with the factor +g instead of -g and X0 with 3 instead of 8/3; both must fail.
usage: python ref_dict.py L h0 g0 s0 qexp|alt [path to swarm/M50]
"""
import sys, time
from fractions import Fraction
from math import comb
import sympy as sp
from flint import fmpq
sys.path.insert(0, sys.argv[6] if len(sys.argv) > 6 else 'swarm/M50')
from e50 import Exporter, cjet_names, cjet_stage

L = int(sys.argv[1])
PT = tuple(Fraction(v) for v in sys.argv[2:5])
MODE = sys.argv[5]
import os
NEG = os.environ.get('NEG') == '1'
QEXP = {5: ['T[0,1,0]', 'T[0,0,1]'], 6: ['T[1,1,0]', 'T[1,0,1]'],
        7: ['T[0,3,0]', 'T[0,2,1]', 'T[0,1,2]', 'T[2,0,1]'], 8: ['T[1,3,0]', 'T[1,2,1]', 'T[1,1,2]', 'T[3,0,1]'],
        9: ['T[0,3,2]', 'T[0,4,1]', 'T[0,5,0]', 'T[2,2,1]', 'T[0,1,4]', 'T[4,0,1]'],
        10: ['T[1,5,0]', 'T[1,4,1]', 'T[1,3,2]', 'D[3,3,0]', 'T[1,1,4]', 'T[5,0,1]'],
        11: ['T[0,7,0]', 'T[0,6,1]', 'T[0,5,2]', 'T[2,4,1]', 'T[0,3,4]', 'T[0,2,5]', 'T[0,1,6]', 'T[6,0,1]']}
t0 = time.time()
Ex = Exporter(L, point=PT, p=0, verbose=False)
raw = Ex.raw()
W0 = Ex.W[(0, 0, 0)]
assert W0.is_constant()
W0 = sp.Rational(str(W0.leading_coefficient()))
h, g, s = [sp.Rational(v.numerator, v.denominator) for v in PT]
print('e50 raw rows at (h0, g0, s0) = %s built (%.1fs); W(0) = %s (2 g0 = %s); mode %s' % (
    tuple(str(v) for v in PT), time.time() - t0, W0, 2 * g, MODE), flush=True)
assert W0 == 2 * g
names, gen, ix = Ex.names, Ex.gen, Ex.ix
cj = cjet_names(L)


def lab_key(lab):
    return lab[0], tuple(int(t) for t in lab[2:-1].split(','))


def fq(c):
    return sp.Rational(int(c.p), int(c.q))


# ------------------------------------------------------------------ own c-jet elimination over Q
solved = {}
rows, piv = {}, {}
for w in range(5, L + 1):
    imgs = [solved.get(n, gen[n]) for n in names]
    R = [(lab, f.compose(*imgs) if solved else f) for lab, f in raw[w]]
    R = [(lab, f) for lab, f in R if not f.is_zero()]
    top = [n for n in cj if cjet_stage(n) == w]
    for lab, f in R:
        for n in cj:
            if cjet_stage(n) < w:
                assert f.degrees()[ix[n]] == 0
            elif f.degrees()[ix[n]]:
                assert f.degrees()[ix[n]] == 1 and f.derivative(ix[n]).is_constant(), (lab, n)
    coef = {lab: [fq(f.derivative(ix[n]).leading_coefficient()) if f.degrees()[ix[n]] else sp.Integer(0) for n in top]
            for lab, f in R}
    if MODE == 'qexp':
        P = QEXP[w]
    else:
        P, M = [], sp.zeros(0, len(top))
        for lab, f in reversed(R):
            M2 = M.col_join(sp.Matrix([coef[lab]]))
            if M2.rank() > M.rank():
                P.append(lab); M = M2
            if len(P) == len(top):
                break
    A = sp.Matrix([coef[lab] for lab in P])
    assert A.shape == (len(top), len(top)) and A.det() != 0, (w, P)
    Ainv = A.inv()
    fd = dict(R)
    bs = []
    for lab in P:
        f = fd[lab]
        for k, n in enumerate(top):
            c = coef[lab][k]
            if c:
                f = f - gen[n] * fmpq(int(c.p), int(c.q))
        bs.append(f)
    for k, n in enumerate(top):
        e = Ex.zero
        for r in range(len(P)):
            c = -Ainv[k, r]
            if c:
                e = e + bs[r] * fmpq(int(c.p), int(c.q))
        solved[n] = e
    imgs = [solved.get(n, gen[n]) for n in names]
    out = {}
    for lab, f in R:
        f2 = f.compose(*imgs)
        if lab in P:
            assert f2.is_zero(), lab
        elif not f2.is_zero():
            out[lab] = f2
    rows[w], piv[w] = out, P
    print('stage %d: %d rows, c-jet pivot rows %s, %d left (%.1fs)' % (w, len(R), P, len(out), time.time() - t0), flush=True)

# ------------------------------------------------------------------ rule side (sympy)
X, Y, Z, q = sp.symbols('X Y Z q', real=True)
zeta = X + sp.I * Y


def ReIm(n):
    e = sp.expand(zeta ** n)
    return sp.re(e), sp.im(e)


def mono(lab):
    kind, (i, j, k) = lab_key(lab)
    return (i, k, j + 1) if kind == 'T' else (i, k + 1, j)


def rowval(lab, E):
    kind, (i, j, k) = lab_key(lab)
    P = sp.Poly(E, X, Y, Z)
    a, b, c = mono(lab)
    cf = P.coeff_monomial(X ** a * Y ** b * Z ** c)
    return sp.expand((-1) ** k * ((j + 1) if kind == 'T' else 2 * (k + 1)) * W0 * cf)


def solveE(Phi, w):
    d = w - 3
    mons = [(a, b, d - a - b) for a in range(d + 1) for b in range(d - a + 1) if (d - a) % 2 == 0]
    cs = sp.symbols('e0:%d' % len(mons))
    E = sum(c * X ** a * Y ** b * Z ** cc for c, (a, b, cc) in zip(cs, mons))
    lhs = sp.Poly(sp.expand(sp.diff(E, X, 2) + sp.diff(E, Y, 2) + sp.diff(E, Z, 2) - sp.diff(Phi, Z)), X, Y, Z)
    eqs = list(lhs.coeffs())
    P = sp.Poly(E, X, Y, Z)
    for m in [mono(lab) for lab in piv[w]] + [(d, 0, 0)]:
        eqs.append(P.coeff_monomial(X ** m[0] * Y ** m[1] * Z ** m[2]))
    sol = sp.solve(eqs, cs, dict=True)
    assert len(sol) == 1 and len(sol[0]) == len(cs), 'E not unique'
    return sp.expand(E.subs(sol[0]))


def colof(f, v):
    """coefficient of v in f as a sympy expression in the other unknowns (q for nr2), or None if f is not linear in v"""
    i = ix[v]
    if f.degrees()[i] == 0:
        return sp.Integer(0)
    if f.degrees()[i] > 1:
        return None
    c = f.derivative(i)
    out = sp.Integer(0)
    for mon, co in c.to_dict().items():
        t = fq(co)
        for jj, e in enumerate(mon):
            if e:
                if names[jj] != 'nr2':
                    return 'jet-dependent'
                t *= (q / 2) ** int(e)
        out += t
    return sp.expand(out)


allok = True
for w in range(5, L + 1):
    n, N, kap = w - 3, w - 5, (w - 2) * (w - 3) * (w - 4)
    R5, I5 = ReIm(N)
    G = 8 * s * kap * R5 * Z
    SH = 8 * (2 * h + s) * kap * R5 * Z
    SB = (1 if NEG else -1) * g * kap * X ** N * Z
    dirs = {'a%dv' % n: -G / (n + 1), 'ni%d' % n: (2 * SB - SH - G) / (n + 1),
            's%dv' % (n - 1): -2 * (SH - SB) / (n * (n + 1))}
    Es = {v: solveE(sp.expand(P), w) for v, P in dirs.items()}
    nA = nbad = 0
    for lab, f in sorted(rows[w].items()):
        for v, Ev in Es.items():
            got, pred = colof(f, v), rowval(lab, Ev)
            nA += 1
            if got is None or got == 'jet-dependent' or sp.simplify(got - pred) != 0:
                nbad += 1
                print('   (A) MISMATCH stage %d %s %s: e50 %s, rule %s' % (w, lab, v, got, pred))
    print('stage %d (A) a, ni, s columns: %d entries, %d mismatches' % (w, nA, nbad), flush=True)
    allok &= nbad == 0
    if w >= 7:
        _, Ik = ReIm(w - 6)
        Kz2 = 8 * h * (w - 3) * (w - 4) * (w - 5) * Ik * Z ** 2
        if w == 10:
            alpha = 1344 * h**2 - 504 * h * g - 6720 * h * s + 1344 * g * s + 2688 * s**2 - 168
            R5_, _ = ReIm(5)
            Kfull = sp.expand(1680 * h * ReIm(4)[1] * Z ** 2 + ((-1344 * q + alpha) * R5_ - 2688 * h * (h + 2 * s) * X ** 5
                                                                  + 13440 * h * (h + 2 * s) * X * Y ** 4) * Z)
            EK = solveE(Kfull, w)
            sig = comb(n - 1, 2) - 1 + n * (n + 1) // 2
        else:
            EK = solveE(sp.expand(Kz2), w)
        nB = nbad = 0
        for lab, f in sorted(rows[w].items()):
            kind, (i, j, k) = lab_key(lab)
            reads_z1 = (kind == 'T' and j == 0) or (kind == 'D' and j == 1)
            if w != 10 and not reads_z1:
                continue
            got = colof(f, 'nr%d' % n)
            pred = -rowval(lab, EK)
            if w == 10:
                pred += -(n + 1) * (h + s) * (rowval(lab, Es['ni%d' % n]) - rowval(lab, Es['a%dv' % n])) \
                        + (h + s) * sig * rowval(lab, Es['s%dv' % (n - 1)])
            nB += 1
            if got is None or got == 'jet-dependent' or sp.expand(got - pred) != 0:
                nbad += 1
                print('   (B) MISMATCH stage %d %s: e50 %s, rule %s' % (w, lab, got, sp.expand(pred)))
        print('stage %d (B) nr column on %s: %d rows, %d mismatches' % (
            w, 'all rows (full K)' if w == 10 else 'the Z^1 rows (K pivot)', nB, nbad), flush=True)
        allok &= nbad == 0
    if w >= 7 and MODE == 'qexp':
        X0 = (3 if NEG else sp.Rational(8, 3)) * h * s * (w - 3) * (w - 4) * (w - 5) * (w - 6) * ReIm(w - 7)[0] * Z ** 3
        EX = solveE(sp.expand(X0), w)
        nC = nbad = 0
        for lab, f in sorted(rows[w].items()):
            kind, (i, j, k) = lab_key(lab)
            if not ((kind == 'T' and j == 1) or (kind == 'D' and j == 2)):
                continue
            cs5, ca, cni = colof(f, 's%dv' % (w - 5)), colof(f, 'a%dv' % (w - 4)), colof(f, 'ni%d' % (w - 4))
            nC += 1
            if any(c is None or c == 'jet-dependent' for c in (cs5, ca, cni)):
                nbad += 1
                print('   (C) stage %d %s: a column is jet-dependent: %s %s %s' % (w, lab, cs5, ca, cni))
                continue
            got = (w - 3) * ((w - 4) * s * cs5 - 2 * h * ca - s * cni)
            pred = rowval(lab, EX)
            if sp.expand(got - pred) != 0:
                nbad += 1
                print('   (C) MISMATCH stage %d %s: e50 %s, rule %s' % (w, lab, got, pred))
        print('stage %d (C) X0 on the Z^2 rows: %d rows, %d mismatches' % (w, nC, nbad), flush=True)
        allok &= nbad == 0
print('ALL CHECKS PASS: %s  (L = %d, point %s, mode %s%s; %.1fs)' % (allok, L, tuple(str(v) for v in PT), MODE, ', NEGATIVE CONTROL' if NEG else '', time.time() - t0))
