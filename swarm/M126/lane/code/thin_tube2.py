"""
Second order in the thin-tube scaling (T) near the toroidal data, case II (result.md, Section 7f, Proposition 7.9).

Ansatz:  K = k0 + e K1 + e^2 K2,  Q = e Q1 + e^2 Q2,  g = e^2 (gamma + e g3 + e^2 g4),  constants as in thin_tube.py with the
leading values of case II:  bFG = -2 aF aG,  bGG = -2 aG^2,  bFF = -aF^2 + (2 aF aG k0 Re(gamma) + aG^2 |gamma|^2)/k0^2.
(L2) gives  Q1 = -K1'/(2k0),  g3 = conj(gamma) K1/k0,  Q2 = (gamma - K2' - 2 conj(K1) Q1)/(2k0),
            g4' = eta k0 - 2 conj(gamma) Q2 - 2 conj(g3) Q1.
The program extracts the coefficients of the next order of C3 (e^2), w11 (e^0), e03, e12 (e^0) and proves, exactly:
 (1) the second-order fields enter through the same rows as the first-order fields (at the relevant frequency);
 (2) for first-order solutions K1 (in the kernel of the C3 row at each frequency) all compatibility conditions of the
     second-order equations at a non-zero frequency vanish identically: second harmonic 2 nu of one mode, and the
     frequency n1 + n2 of two arbitrary modes (n1, n2 symbols);
 (3) the mean (frequency 0) parts of C3, e03, e12 for a one-mode first-order solution of amplitude t are consistent:
     their real parts determine aFF and aFFF, and the two remaining equations both say
         eta k0^2 = |gamma|^2 - 8 Gamma^2 |t|^2 nu^4 k0^3 (aF k0 + aG Re gamma) - 2 k0 Gamma tau2,
     where tau2 = theta_2/L is the mean torsion at second order (the mean of K2' is i k0 tau2; free constant here).
     This is the formula of Proposition 7.8(d) (derived there by hand from (S4.1)).
Run: python3 code/thin_tube2.py        (about 1 minute)
"""
import sys, time
from fractions import Fraction as Fr
import dalg
from dalg import P
import level4
from level4 import cj

t0 = time.time()
d4 = level4.compute(3, verbose=False)
polys = {'C3': d4['C3'], 'w11': d4['w11'], 'e03': d4['e03'], 'e03c': cj(d4['e03']), 'e12': d4['e12'], 'e12c': cj(d4['e12'])}
dalg.INV_PAIRS[:] = [('e', 'ei'), ('k0', 'k0i'), ('S', 'Si')]
c = lambda x: P.const(Fr(x))
V = P.var
I, e, ei, k0, k0i, ga, gab, nu = V('I'), V('e'), V('ei'), V('k0'), V('k0i'), V('ga'), V('gab'), V('nu')
aF, aG, bFF, bFG, bGG = V('aF'), V('aG'), V('bFF'), V('bFG'), V('bGG')
K1, Kb1, G3, Gb3, K2, Kb2, G4, Gb4 = (V(x) for x in ('K1', 'Kb1', 'G3', 'Gb3', 'K2', 'Kb2', 'G4', 'Gb4'))
sub = {'K0': k0 + e * K1 + e * e * K2, 'Kb0': k0 + e * Kb1 + e * e * Kb2,
       'u0': k0i - e * K1 * k0i ** 2 + e * e * (K1 * K1 * k0i ** 3 - K2 * k0i ** 2),
       'ub0': k0i - e * Kb1 * k0i ** 2 + e * e * (Kb1 * Kb1 * k0i ** 3 - Kb2 * k0i ** 2),
       'g0': e * e * (ga + e * G3 + e * e * G4), 'gb0': e * e * (gab + e * Gb3 + e * e * Gb4),
       'hF': e ** 4 * V('eta'), 'hFF': e ** 2 * V('aFF'), 'omF': ei ** 2 * aF, 'omG': ei ** 4 * aG,
       'hFFF': V('aFFF'), 'lFF': ei ** 4 * bFF, 'lFG': ei ** 6 * bFG, 'lGG': ei ** 8 * bGG}
for j in range(6):
    sub[f'Q{j}'] = e * V(f'q{j}') + e * e * V(f'r{j}'); sub[f'Qb{j}'] = e * V(f'qb{j}') + e * e * V(f'rb{j}')
first = {'K1', 'Kb1', 'G3', 'Gb3'} | {f'q{j}' for j in range(6)} | {f'qb{j}' for j in range(6)}
second = {'K2', 'Kb2', 'G4', 'Gb4'} | {f'r{j}' for j in range(6)} | {f'rb{j}' for j in range(6)}


def by_order(p, omax):
    out = {}
    for mono, cf in p.d.items():
        dd = dict(mono)
        o = dd.pop('e', 0) - dd.pop('ei', 0)
        if o > omax:
            continue
        key = tuple(sorted(dd.items()))
        out.setdefault(o, {})
        out[o][key] = out[o].get(key, 0) + cf
    return {o: P({m: v for m, v in dct.items() if v != 0}) for o, dct in out.items()}


lin_order = {'C3': 1, 'w11': -1, 'e03': -1, 'e03c': -1, 'e12': -1, 'e12c': -1}
lin, sec = {}, {}
for nm, p in polys.items():
    bo = by_order(p.subs(sub), lin_order[nm] + 1)
    lin[nm] = bo[lin_order[nm]]; sec[nm] = bo[lin_order[nm] + 1]
    kinds = set((sum(x for v, x in mono if v in first), sum(x for v, x in mono if v in second)) for mono in sec[nm].d)
    assert kinds <= {(0, 0), (0, 1), (2, 0)}, (nm, kinds)
print("expansions done; the second-order coefficients are (constants) + (linear in second-order fields) + (quadratic in first-order fields)   [%.0fs]" % (time.time() - t0), flush=True)
dalg.INV_PAIRS[:] = [('k0', 'k0i'), ('S', 'Si')]
dgam = ga - gab
caseII = {'bFG': c(-2) * aF * aG, 'bGG': c(-2) * aG * aG,
          'bFF': c(-1) * aF * aF + (aF * aG * k0 * (ga + gab) + aG * aG * ga * gab) * k0i * k0i}


def amp(w, Am, Bm):
    m = {'K1': Am, 'Kb1': Bm, 'G3': gab * Am * k0i, 'Gb3': ga * Bm * k0i}
    for j in range(6):
        m[f'q{j}'] = c(Fr(-1, 2)) * (I * w) ** (j + 1) * Am * k0i
        m[f'qb{j}'] = c(Fr(-1, 2)) * (I * w) ** (j + 1) * Bm * k0i
    return m


def row(nm, w):
    q = lin[nm].subs(amp(w, V('XA'), V('XB')))
    assert (q - q.coeff('XA', 1) * V('XA') - q.coeff('XB', 1) * V('XB')).is_zero()
    return q.coeff('XA', 1).subs(caseII), q.coeff('XB', 1).subs(caseII)


def parts(nm):
    Sx = sec[nm]
    p00 = P({m: v for m, v in Sx.d.items() if all(vv not in first and vv not in second for vv, x in m)})
    p01 = P({m: v for m, v in Sx.d.items() if sum(x for vv, x in m if vv in second) == 1})
    p20 = P({m: v for m, v in Sx.d.items() if sum(x for vv, x in m if vv in first) == 2})
    return p00, p01, p20


# ---- two modes: frequencies n1 and n2 = S - n1 (S != 0); amplitudes (A1, B1), (A2m, B2m) of (K1, Kb1)
n1, S, Si = V('n1'), V('S'), V('Si')
n2 = S - n1
A1, B1, A2m, B2m, A2, Bb2 = V('A1'), V('B1'), V('A2m'), V('B2m'), V('A2'), V('Bb2')
m1, m2 = amp(n1, A1, B1), amp(n2, A2m, B2m)
msum = {k: m1[k] + m2[k] for k in m1}


def bilinear(p, a=('A1', 'B1'), b=('A2m', 'B2m'), mp=None):
    q = p.subs(mp if mp is not None else msum)
    return P({mono: cf for mono, cf in q.d.items()
              if sum(dict(mono).get(x, 0) for x in a) == 1 and sum(dict(mono).get(x, 0) for x in b) == 1})


KbQ, KQb = bilinear(Kb1 * V('q0')), bilinear(K1 * V('qb0'))
Q2 = (c(-1) * I * S * A2 - c(2) * KbQ) * k0i / 2
Qb2 = (c(-1) * I * S * Bb2 - c(2) * KQb) * k0i / 2
msub2 = {'K2': A2, 'Kb2': Bb2, 'G4': gab * A2 * k0i + c(2) * I * dgam * Si * k0i * KbQ,
         'Gb4': ga * Bb2 * k0i - c(2) * I * dgam * Si * k0i * KQb}
for j in range(6):
    msub2[f'r{j}'] = (I * S) ** j * Q2; msub2[f'rb{j}'] = (I * S) ** j * Qb2
Qd, rS = {}, {}
for nm in lin:
    p00, p01, p20 = parts(nm)
    Tn = (p01.subs(msub2) + bilinear(p20)).subs(caseII)
    rA, rB = Tn.coeff('A2', 1), Tn.coeff('Bb2', 1)
    rS[nm] = row(nm, S)
    assert (rA - rS[nm][0]).is_zero() and (rB - rS[nm][1]).is_zero(), nm
    Qd[nm] = Tn - rA * A2 - rB * Bb2
print("(1) second-order fields enter through the first-order rows at the frequency S = n1 + n2: OK   [%.0fs]" % (time.time() - t0), flush=True)
c1, c2 = row('C3', n1), row('C3', n2)
sol = {'A1': c1[1], 'B1': c(-1) * c1[0], 'A2m': c2[1], 'B2m': c(-1) * c2[0]}
assert Qd['e12'].subs(sol).is_zero() and Qd['e12c'].subs(sol).is_zero()
for nm in ('w11', 'e03', 'e03c'):
    assert ((Qd[nm] * rS['C3'][0] - Qd['C3'] * rS[nm][0]).subs(sol)).is_zero(), nm
    assert ((Qd[nm] * rS['C3'][1] - Qd['C3'] * rS[nm][1]).subs(sol)).is_zero(), nm
print("(2) compatibility at the frequency n1 + n2 (n1, n2 symbolic; includes the second harmonic n1 = n2): identically satisfied   [%.0fs]" % (time.time() - t0), flush=True)
# ---- mean part for one mode of frequency nu: amplitudes (A, Bb) at +nu and (B, Ab) at -nu
A, Bb, B, Ab, t, tb = V('A'), V('Bb'), V('B'), V('Ab'), V('t'), V('tb')
mp_, mm_ = amp(nu, A, Bb), amp(c(-1) * nu, B, Ab)
ms0 = {k: mp_[k] + mm_[k] for k in mp_}
mean = lambda p: bilinear(p, ('A', 'Bb'), ('B', 'Ab'), ms0)
# tau2: the mean torsion at second order, i.e. the holonomy of the parallel frame, oint tau ds = e^2 L tau2 + ...;
# then K2 = i k0 tau2 s + (periodic), and the mean of K2' in (L2) is i k0 tau2 (for a closed curve tau2 is determined
# by K1, see result.md; here it is kept as a free real constant)
tau2 = V('tau2')
msub0 = {'K2': V('K20'), 'Kb2': V('Kb20'), 'G4': V('c4'), 'Gb4': V('cb4'),
         'r0': (ga - I * k0 * tau2 - c(2) * mean(Kb1 * V('q0'))) * k0i / 2,
         'rb0': (gab + I * k0 * tau2 - c(2) * mean(K1 * V('qb0'))) * k0i / 2}
for j in range(1, 6):
    msub0[f'r{j}'] = P(); msub0[f'rb{j}'] = P()
cp, cm = row('C3', nu), row('C3', c(-1) * nu)
sol0 = {'A': t * cp[1], 'Bb': c(-1) * t * cp[0], 'B': c(-1) * tb * cm[1], 'Ab': tb * cm[0]}     # Ab = conj(A), B = conj(Bb)
gr, Gm, T2 = V('gr'), V('Gm'), V('T2')
real_sub = {'ga': gr + I * Gm, 'gab': gr - I * Gm}


def split(p):
    q = p.subs(real_sub); re_, im_ = {}, {}
    for mono, cf in q.d.items():
        dd = dict(mono)
        a_, b_ = dd.pop('t', 0), dd.pop('tb', 0)
        assert a_ == b_
        if a_:
            dd['T2'] = a_
        tgt = im_ if dd.pop('I', 0) else re_
        key = tuple(sorted(dd.items()))
        tgt[key] = tgt.get(key, 0) + cf
    return P({k: v for k, v in re_.items() if v != 0}), P({k: v for k, v in im_.items() if v != 0})


M = {}
for nm in ('C3', 'w11', 'e03', 'e12'):
    p00, p01, p20 = parts(nm)
    M[nm] = (p00 + p01.subs(msub0) + mean(p20)).subs(caseII).subs(sol0)
assert set(M['w11'].vars()) & {'t', 'tb', 'aFF', 'aFFF', 'eta'} == set()         # w11: only K20, c4 (free shifts) enter
C3re, C3im = split(M['C3']); e12re, e12im = split(M['e12']); e03re, e03im = split(M['e03'])
assert C3im.is_zero() and (e12re - c(3) * e03re).is_zero()
aFF, aFFF, eta = V('aFF'), V('aFFF'), V('eta')
s_ = aF * k0 + aG * gr
bracket = eta * k0 * k0 - (gr * gr + Gm * Gm) + c(8) * Gm * Gm * T2 * nu ** 4 * k0 ** 3 * s_ + c(2) * k0 * Gm * tau2
# e12im - e03im  and  the elimination of aFF between C3re and e12im both reduce to  s_ * bracket = 0
assert ((e12im - e03im) * c(Fr(3, 2)) * k0 - Gm * aG * s_ * bracket).is_zero()
assert (C3re * Gm * aG - c(2) * k0 * k0 * e12im + c(2) * Gm * aG * k0 * s_ * bracket).is_zero()
assert (e12re.coeff('aFFF', 1) + c(Fr(1, 2)) * k0 ** 3).is_zero() and (C3re.coeff('aFF', 1) + k0 ** 4).is_zero()
print("(3) mean equations: w11 fixes only free shifts; Re e12 = 3 Re e03 gives aFFF; C3 gives aFF; the remaining two equations are both")
print("    (aF k0 + aG Re gamma) * [ eta k0^2 - |gamma|^2 + 8 Gamma^2 |t|^2 nu^4 k0^3 (aF k0 + aG Re gamma) + 2 k0 Gamma tau2 ] = 0   [%.0fs]" % (time.time() - t0))
print("ALL CHECKS PASSED")
