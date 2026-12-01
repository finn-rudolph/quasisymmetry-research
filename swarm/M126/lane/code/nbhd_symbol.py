"""
Structure of the limit equations at the circle that is relevant for a neighbourhood version of Theorem 10
(result.md, Section 8.3, item 2(b)).  Exact.  Not used in any proof.

With E1, E2, E3 (Proposition 7.12(a)) and M3 = 2|K|^4 D0(I3) (leading part of C3), linearised at the circle
K = k0 + e K1, Q = -e K1'/(2 k0), G = gamma + e conj(gamma) K1/k0, K1 = kappa1 + i k0 Theta1:
 (1) the complex equation E1 = 0 is, to first order, a FOURTH-order system for (kappa1, Theta1) whose principal symbol
     at the frequency nu,
          nu^4 [ -(i/2) k0^3   (1/2) k0^4 ]        (rows: the parts exp(i nu s) and exp(-i nu s) of E1;
               [  (i/2) k0^3   (1/2) k0^4 ]         columns: kappa1, Theta1)
     does not depend on any constant and is invertible (determinant -(i/2) k0^7 nu^8): elliptic.
 (2) the nonlinear equations contain derivatives of Q of one order more, with coefficients that vanish on the circle:
          E1 = -8i |K|^2 conj(Q) Q'''' + ...,   E2 = -(4/3) (K/Kb^2) conj(Q) Q'''' + ...,
          E3 = (16i/|K|^2) (conj(Q) Q'''' - Q conj(Q)'''') + ...,   M3 = 8 |K|^2 (conj(Q) Q'' + Q conj(Q)'') + ...
     (degenerate quasilinear: a loss of one derivative with respect to the linearisation at the circle).
 (3) the combination  E1 + (i/2) D0^2(M3) + (|K|^4/4) E3  contains no fourth derivative of Q or conj(Q).
 (4) with the top-order terms included, the frozen-coefficient rows of E1, conj(E1), E2, conj(E2), E3, M3 at the
     frequency nu (k0 = 1, Q frozen and of the order of 1/nu) all contain the factor (1 - 8 i nu conj(Q)) on the
     amplitude A and (1 - 8 i nu Q) on conj(B): the top-order terms complete the principal parts by the first-order
     factor 1 - 8 conj(Q) d/ds.  So the full system has real characteristics where Q is purely imaginary.
Run: python3 code/nbhd_symbol.py        (3 s)
"""
import io
import contextlib

src = open(__file__.replace('nbhd_symbol.py', 'thin_tube4.py')).read()
with contextlib.redirect_stdout(io.StringIO()):
    exec(src[:src.index("import os\nimport pickle\npickle.dump")])


def lead(p):
    dg = max(dict(m).get('nu', 0) for m in p.d)
    return dg, p.coeff('nu', dg)


rows = {nm: circle(E[nm])[1] for nm in ('E1', 'E1c')}
want = {'E1': (c(Fr(-1, 2)) * I * k0 ** 3, c(Fr(1, 2)) * k0 ** 4), 'E1c': (c(Fr(1, 2)) * I * k0 ** 3, c(Fr(1, 2)) * k0 ** 4)}
for nm, (rA, rB) in rows.items():
    for j, p in enumerate((rA + rB, I * k0 * (rA - rB))):          # columns kappa1, Theta1
        dg, lc = lead(p)
        assert dg == 4 and (lc - want[nm][j]).is_zero(), (nm, j, dg, lc)
print("(1) principal symbol of the linearisation of E1 at the circle: nu^4 [[-(i/2) k0^3, (1/2) k0^4], [(i/2) k0^3, (1/2) k0^4]]: OK")

dalg.INV_PAIRS[:] = [('K0', 'u0'), ('Kb0', 'ub0')]
assert (E['E1'].coeff('Q4', 1) + c(8) * I * K * Kb * Qb[0]).is_zero() and E['E1'].coeff('Qb4', 1).is_zero()
assert (E['E2'].coeff('Q4', 1) + c(Fr(4, 3)) * K * Qb[0] * ub * ub).is_zero() and E['E2'].coeff('Qb4', 1).is_zero()
assert (E['E3'].coeff('Q4', 1) - c(16) * I * Qb[0] * u * ub).is_zero() and (E['E3'].coeff('Qb4', 1) + c(16) * I * Q[0] * u * ub).is_zero()
assert (C30.coeff('Q2', 1) - c(8) * K * Kb * Qb[0]).is_zero() and (C30.coeff('Qb2', 1) - c(8) * K * Kb * Q[0]).is_zero()
assert all(v not in p.vars() for p in (E['E1'], E['E2'], E['E3']) for v in ('Q5', 'Qb5')) and all(v not in C30.vars() for v in ('Q3', 'Qb3'))
print("(2) top-order terms: E1 = -8i|K|^2 Qb Q4 + ..., E2 = -(4/3)(K/Kb^2) Qb Q4 + ..., E3 = 16i (Qb Q4 - Q Qb4)/|K|^2 + ...,")
print("    M3 = 8|K|^2 (Qb Q2 + Q Qb2) + ...: OK")


def rule0(v):
    if v == 'K0':
        return c(-2) * Kb * Q[0]
    if v == 'Kb0':
        return c(-2) * K * Qb[0]
    if v == 'G':
        return c(-2) * Gb * Q[0]
    if v == 'Gb':
        return c(-2) * G * Qb[0]
    if v == 'u0':
        return c(2) * u * u * Kb * Q[0]
    if v == 'ub0':
        return c(2) * ub * ub * K * Qb[0]
    if v[:2] == 'Qb' and v[2:].isdigit():
        return V('Qb%d' % (int(v[2:]) + 1))
    if v[0] == 'Q' and v[1:].isdigit():
        return V('Q%d' % (int(v[1:]) + 1))
    return P()


dalg.set_derivation(rule0)
comb = E['E1'] + half * I * C30.D().D() + (K * Kb) ** 2 * E['E3'] / 4
assert 'Q4' not in comb.vars() and 'Qb4' not in comb.vars()
print("(3) E1 + (i/2) D0^2(M3) + (|K|^4/4) E3 contains no fourth derivative of Q, conj(Q): OK")

# (4) frozen-coefficient symbols with the top-order terms (k0 = 1; Q frozen, of the order of 1/nu):
#     delta Q = -(i nu/2) A exp(i nu s),  delta conj(Q) = -(i nu/2) conj(B) exp(i nu s)
one = {'K0': c(1), 'Kb0': c(1), 'u0': c(1), 'ub0': c(1)}
nuv, q0, qb0 = V('nu'), Q[0], Qb[0]


def deg_in_Q(p, dq):
    out = {}
    for mono, cf in p.d.items():
        dd = dict(mono)
        if set(dd) - {'Q0', 'Qb0', 'I'}:
            continue
        if dd.get('Q0', 0) + dd.get('Qb0', 0) == dq:
            out[mono] = cf
    return P(out)


def frozen_rows(p, top):
    fac = c(Fr(-1, 2)) * I * nuv
    r = []
    for pre in ('Q', 'Qb'):
        r.append((deg_in_Q(p.coeff('%s%d' % (pre, top), 1).subs(one), 1) * (I * nuv) ** top
                  + deg_in_Q(p.coeff('%s%d' % (pre, top - 1), 1).subs(one), 0) * (I * nuv) ** (top - 1)) * fac)
    return r


fA = c(1) - c(8) * I * nuv * qb0          # factor for the amplitude A
fB = c(1) - c(8) * I * nuv * q0           # factor for the amplitude conj(B)
E1c = cjS(E['E1'])
E2c = cjS(E['E2'])
expect = {'E1': (c(Fr(-1, 2)) * I * nuv ** 4, P()), 'E1c': (P(), c(Fr(1, 2)) * I * nuv ** 4),
          'E2': (c(Fr(-1, 12)) * nuv ** 4, P()), 'E2c': (P(), c(Fr(-1, 12)) * nuv ** 4),
          'E3': (I * nuv ** 4, c(-1) * I * nuv ** 4), 'M3': (c(Fr(-1, 2)) * nuv ** 2, c(Fr(-1, 2)) * nuv ** 2)}
for nm, p, top in (('E1', E['E1'], 4), ('E1c', E1c, 4), ('E2', E['E2'], 4), ('E2c', E2c, 4), ('E3', E['E3'], 4), ('M3', C30, 2)):
    rA, rB = frozen_rows(p, top)
    assert (rA - expect[nm][0] * fA).is_zero() and (rB - expect[nm][1] * fB).is_zero(), nm
print("(4) with the top-order terms, the frozen-coefficient rows at the frequency nu are multiples of")
print("    (1 - 8 i nu conj(Q)) A  and  (1 - 8 i nu Q) conj(B)   for all of E1, conj(E1), E2, conj(E2), E3, M3: OK")
print("    => real characteristics where Q is purely imaginary, at nu = +-1/(8 Im Q)")
print("ALL CHECKS PASSED")
