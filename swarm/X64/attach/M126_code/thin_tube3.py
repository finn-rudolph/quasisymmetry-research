"""
Sub-case a_G = 0 of case II of the thin-tube scaling: the next order of level 4 (result.md, Section 7f, Proposition 7.11).

Constants:  omF = aF/e^2,  omG = aG2/e^2,  lFF = (-aF^2 + e^2 dFF)/e^4,  lFG = dFG/e^4,  lGG = dGG/e^6,
            hF = e^4 eta,  hFF = e^2 aFF,  hFFF = aFFF
            (to leading order: w = c (F - F0), the function w of an axisymmetric field with a pure "beta" hexapole).
Axis:       K = k0 + e K1,  Q = e Q1 = -e K1'/(2 k0),  g = e^2 (gamma + e conj(gamma) K1/k0),  gamma = gr + i Gm.
For these constants the level-4 polynomials w11, e03, e12 have no terms of order e^-2, e^-1; their terms of order e^0
are constants (background relations); and their terms of order e^1 are LINEAR in K1.  For a Fourier mode
K1 = A exp(i nu s) + B exp(-i nu s) with (A, conj B) = t (2 Gm aF - k0 nu/2, 2 Gm aF + k0 nu/2)  [the solution of the
level-3 equation kappa1'' = 4 Gm aF tau1] the program computes these terms: five complex numbers per unit t
(w11, e03, conj e03, e12, conj e12), affine in the constants (dFF, dFG, dGG, aG2, aFFF), and proves that they vanish for
some choice of the constants iff
      Qn(y) := 384 y^2 + (64 k0^2 nu^2 - 16 nu^4) y + k0^2 nu^6 = 0,      y = Gm^2 aF^2,
and that for k0 = 1, nu = n, y = 9 t this is n^2/2 times the exceptional polynomial q_n(t) of Proposition 7.6.
Run: python3 code/thin_tube3.py        (2 s)
"""
import time
from fractions import Fraction as Fr
import dalg
from dalg import P
import level4
from level4 import cj

t0 = time.time()
d4 = level4.compute(3, verbose=False)
polys = {'C3': d4['C3'], 'w11': d4['w11'], 'e03': d4['e03'], 'e03c': cj(d4['e03']), 'e12': d4['e12'], 'e12c': cj(d4['e12'])}
dalg.INV_PAIRS[:] = [('e', 'ei'), ('k0', 'k0i')]
c = lambda x: P.const(Fr(x))
V = P.var
I, e, ei, k0, k0i, ga, gab, nu = V('I'), V('e'), V('ei'), V('k0'), V('k0i'), V('ga'), V('gab'), V('nu')
K1, Kb1 = V('K1'), V('Kb1')
aF, aG2, dFF, dFG, dGG = V('aF'), V('aG2'), V('dFF'), V('dFG'), V('dGG')
sub = {'K0': k0 + e * K1, 'Kb0': k0 + e * Kb1, 'u0': k0i - e * K1 * k0i ** 2, 'ub0': k0i - e * Kb1 * k0i ** 2,
       'g0': e * e * (ga + e * gab * K1 * k0i), 'gb0': e * e * (gab + e * ga * Kb1 * k0i),
       'hF': e ** 4 * V('eta'), 'hFF': e ** 2 * V('aFF'), 'hFFF': V('aFFF'),
       'omF': ei ** 2 * aF, 'omG': ei ** 2 * aG2,
       'lFF': ei ** 4 * (c(-1) * aF * aF + e * e * dFF), 'lFG': ei ** 4 * dFG, 'lGG': ei ** 6 * dGG}
for j in range(6):
    sub[f'Q{j}'] = e * V(f'q{j}'); sub[f'Qb{j}'] = e * V(f'qb{j}')
pert = {'K1', 'Kb1'} | {f'q{j}' for j in range(6)} | {f'qb{j}' for j in range(6)}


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
    return {o: P({m: v for m, v in dct.items() if v != 0}) for o, dct in out.items() if any(v != 0 for v in dct.values())}


def pdeg(pp):
    return sorted(set(sum(x for v, x in mono if v in pert) for mono in pp.d))


first = {}
zeroth = {}
for nm, p in polys.items():
    bo = by_order(p.subs(sub), 1)
    if nm == 'C3':
        assert min(bo) == 1 and pdeg(bo[1]) == [1]
        first[nm] = bo[1]
        continue
    assert min(bo) >= 0, (nm, sorted(bo))
    assert 0 not in bo or pdeg(bo[0]) == [0]
    assert pdeg(bo[1]) == [1], (nm, pdeg(bo[1]))
    first[nm] = bo[1]
    zeroth[nm] = bo.get(0, P())
    print("%s: no terms of order e^-2, e^-1; order e^0: constants (%d terms); order e^1: linear in K1 (%d terms, constants %s)   [%.0fs]" % (
        nm, bo[0].nterms() if 0 in bo else 0, bo[1].nterms(), sorted(set(bo[1].vars()) - pert - {'I', 'k0', 'k0i', 'ga', 'gab'}), time.time() - t0), flush=True)
dalg.INV_PAIRS[:] = [('k0', 'k0i')]
A, Bb, t = V('A'), V('Bb'), V('t')
msub = {'K1': A, 'Kb1': Bb}
for j in range(6):
    msub[f'q{j}'] = c(Fr(-1, 2)) * (I * nu) ** (j + 1) * A * k0i
    msub[f'qb{j}'] = c(Fr(-1, 2)) * (I * nu) ** (j + 1) * Bb * k0i
gr, Gm = V('gr'), V('Gm')
rs = {'ga': gr + I * Gm, 'gab': gr - I * Gm}
rows = {}
for nm, p in first.items():
    q = p.subs(msub).subs(rs)
    rows[nm] = (q.coeff('A', 1), q.coeff('Bb', 1))
# kernel of the C3 row
cA, cB = rows['C3']
kerA, kerB = c(2) * Gm * aF - k0 * nu / 2, c(2) * Gm * aF + k0 * nu / 2
assert (cA * kerA + cB * kerB).is_zero()
print("C3 row annihilates (A, conj B) = (2 Gam aF - k0 nu/2, 2 Gam aF + k0 nu/2): OK")
vals = {}
for nm in ('w11', 'e03', 'e03c', 'e12', 'e12c'):
    vals[nm] = rows[nm][0] * kerA + rows[nm][1] * kerB

# ---- analysis of the five complex numbers (all symbols real; real and imaginary parts = coefficients of I^0, I^1)
dalg.INV_PAIRS[:] = [('k0', 'k0i'), ('nu', 'nui')]
nui = V('nui')
half = c(Fr(1, 2))
re = lambda p: p.coeff('I', 0)
im = lambda p: p.coeff('I', 1)
S03, A03 = (vals['e03'] + vals['e03c']) * half, (vals['e03'] - vals['e03c']) * half
S12, A12 = (vals['e12'] + vals['e12c']) * half, (vals['e12'] - vals['e12c']) * half
E1 = c(2) * aF * aG2 * k0 + dFG * k0 + dGG * gr
U = dFF * k0 * k0 + c(2) * dFG * gr * k0 + dGG * gr * gr + c(2) * aF * aG2 * gr * k0
Dd = Gm * Gm * dGG
Phi = V('aFFF')
# imaginary parts: one condition E1 = 0
assert (im(vals['w11']) + c(8) * Gm ** 2 * nu * k0 * E1).is_zero()
assert (im(S03) - c(Fr(4, 3)) * Gm ** 3 * aF * nu * k0i * E1).is_zero()
assert (im(A03) - c(Fr(1, 3)) * Gm ** 2 * nu ** 2 * E1).is_zero()
assert (im(S12) - c(4) * Gm ** 3 * aF * nu * k0i * E1).is_zero()
assert (im(A12) - Gm ** 2 * nu ** 2 * E1).is_zero()
print("imaginary parts: all five are multiples of E1 = 2 aF aG2 k0 + dFG k0 + dGG gr: OK")
# real parts in terms of U, D, Phi
R1, R2, R3, R4, R5 = re(vals['w11']), re(S03), re(A03), re(S12), re(A12)
assert (R1 - (c(-16) * Gm ** 2 * aF * (U - Dd) + c(96) * Gm ** 2 * aF ** 2 * k0 ** 2 + c(48) * Gm ** 2 * aF ** 2 * nu ** 2
              - k0 ** 2 * nu ** 4)).is_zero()
assert (R2 - Gm * (c(-1) * aF * Phi * k0 ** 2 + nu ** 2 * U * half - c(Fr(11, 3)) * aF * k0 ** 2 * nu ** 2
                   - c(Fr(1, 3)) * aF * nu ** 4 + c(3) * aF ** 3 * gr ** 2 - Gm ** 2 * aF ** 3 + nu ** 2 * Dd / 6)).is_zero()
assert (R3 - (c(Fr(-2, 3)) * Gm ** 2 * aF * nu * k0i * (U + c(3) * Dd) + c(Fr(13, 4)) * Gm ** 2 * aF ** 2 * k0 * nu
              - c(2) * Gm ** 2 * aF ** 2 * nu ** 3 * k0i - c(Fr(3, 4)) * aF ** 2 * gr ** 2 * k0 * nu
              + c(Fr(1, 4)) * Phi * k0 ** 3 * nu + c(Fr(1, 24)) * k0 * nu ** 5)).is_zero()
assert (R4 - Gm * (c(-3) * aF * Phi * k0 ** 2 + nu ** 2 * U * half - c(5) * aF * k0 ** 2 * nu ** 2 - aF * nu ** 4
                   + c(9) * aF ** 3 * gr ** 2 - c(3) * Gm ** 2 * aF ** 3 - nu ** 2 * Dd * half)).is_zero()
assert (R5 - (c(2) * Gm ** 2 * aF * nu * k0i * (U - Dd) - c(Fr(51, 4)) * Gm ** 2 * aF ** 2 * k0 * nu
              - c(6) * Gm ** 2 * aF ** 2 * nu ** 3 * k0i - c(Fr(3, 4)) * aF ** 2 * gr ** 2 * k0 * nu
              + c(Fr(1, 4)) * Phi * k0 ** 3 * nu + c(Fr(1, 8)) * k0 * nu ** 5)).is_zero()
print("real parts R1..R5 in terms of U = dFF k0^2 + 2 dFG gr k0 + dGG gr^2 + 2 aF aG2 gr k0, D = Gm^2 dGG, Phi = aFFF: OK")
# background relations (order e^0)
bgU = U + Dd - c(6) * aF * k0 ** 2
bgP = Phi * k0 ** 2 - c(3) * aF ** 2 * (Gm ** 2 + gr ** 2)
assert (zeroth['w11'].subs(rs) + c(4) * Gm * k0 * bgU).is_zero()
assert (zeroth['e03'].subs(rs) + k0 * bgP / 6).is_zero() and (zeroth['e12'].subs(rs) + k0 * bgP * half).is_zero()
print("order e^0: w11 = -4 Gm k0 (U + D - 6 aF k0^2),  e03 = e12/3 = -(k0/6)(Phi k0^2 - 3 aF^2 |gamma|^2): OK")
# linear combinations
y = Gm ** 2 * aF ** 2
Qn = c(384) * y * y + (c(64) * k0 ** 2 * nu ** 2 - c(16) * nu ** 4) * y + k0 ** 2 * nu ** 6
T2 = c(4) * k0i * nui * R5 + R1 * k0i ** 2 * half
assert (c(3) * R2 - R4 - Gm * nu ** 2 * bgU).is_zero()
assert (T2 - bgP).is_zero()
assert (R5 - R3 - nu * k0i * (c(Fr(4, 3)) * Gm ** 2 * aF * bgU - R1 / 12)).is_zero()
assert (c(32) * Gm * aF * R4 + c(96) * y * T2 + nu ** 2 * R1 + Qn).is_zero()
print("3 R2 - R4 = Gm nu^2 (U + D - 6 aF k0^2);   4 R5/(k0 nu) + R1/(2 k0^2) = Phi k0^2 - 3 aF^2 |gamma|^2;")
print("R5 - R3 = (nu/k0) [ (4/3) Gm^2 aF (U + D - 6 aF k0^2) - R1/12 ];")
print("32 Gm aF R4 + 96 y (4 R5/(k0 nu) + R1/(2 k0^2)) + nu^2 R1 = -Qn(y),  Qn = 384 y^2 + (64 k0^2 nu^2 - 16 nu^4) y + k0^2 nu^6: OK")
print("=> the ten real equations have a solution (dFF, dFG, dGG, aFFF; aG2 free) iff Qn(Gm^2 aF^2) = 0")
# comparison with the exceptional polynomial of Proposition 7.6:  q_n(t) = 62208 t^2/n^2 - 288 (n^2 - 4) t + 2 n^4
n, tt = V('n'), V('tt')
Qn1 = c(384) * (c(9) * tt) ** 2 + (c(64) * n ** 2 - c(16) * n ** 4) * (c(9) * tt) + n ** 6
qn_n2 = c(62208) * tt ** 2 - c(288) * n ** 2 * (n ** 2 - c(4)) * tt + c(2) * n ** 6          # n^2 q_n(t)
assert (c(2) * Qn1 - qn_n2).is_zero()
print("Qn(9 t) at k0 = 1, nu = n  equals  n^2 q_n(t)/2  (q_n of Proposition 7.6): OK")
for nn in range(1, 9):
    disc = (64 * nn ** 2 - 16 * nn ** 4) ** 2 - 4 * 384 * nn ** 6
    pos = disc >= 0 and (64 * nn ** 2 - 16 * nn ** 4) < 0
    print("   n = %d: discriminant %d, %s" % (nn, disc, "two positive roots y" if pos else "no positive root"))
    assert pos == (nn >= 4)
print("ALL CHECKS PASSED   [%.1fs]" % (time.time() - t0))
