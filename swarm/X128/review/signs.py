"""Sign analysis of the elimination polynomials E of decide_indep.txt (referee's own).

Variables as in my hulls: in polar, C, D the free exponent b stands for m (= b); in fast tie m = q - b - 2;
in C, D tie m = b = 2 - q.  Each E must have no zero on its cell.
 1D: exact real roots (sympy) outside the open/closed interval of the cell.
 2D: E (up to sign) has only positive coefficients after a substitution by strictly positive new variables.
"""
import sympy as sp
b, q, s, r = sp.symbols('b q s r', positive=True)
bb, qq = sp.symbols('b q')
ok = []


def roots_outside(name, E, var, lo, hi, lo_closed=False, hi_closed=False):
    P = sp.Poly(sp.expand(E), var)
    rts = sp.real_roots(P)
    bad = [x for x in rts if (x > lo or (lo_closed and x == lo)) and (x < hi or (hi_closed and x == hi))]
    ok.append(not bad)
    print('%-42s roots %s  in cell: %s' % (name, [sp.nsimplify(x) if x.is_rational else sp.N(x, 6) for x in rts], bad or 'none'))


def positive_after(name, E, sub, sign=1):
    F = sign * E
    for k, v in sub.items():            # sequential: q first, then b
        F = F.xreplace({k: v})
    F = sp.expand(F)
    co = sp.Poly(F, *sorted(F.free_symbols, key=str)).coeffs()
    good = all(c > 0 for c in co)
    ok.append(good)
    print('%-42s %s -> coefficients all positive: %s' % (name, sub, good))


# 1D cells
roots_outside('iiSpin shallow spin, -1<q<0', (qq + 2) * (qq + 3), qq, -1, 0)
roots_outside('C/D quadrupole tie, q<1', (qq - 3) * (3*qq - 8) * (5*qq - 12) * (7*qq - 18) * (11*qq**2 - 72*qq + 108),
              qq, -sp.oo, 1)
roots_outside('polar small pole wall, 0<m<1', 2*bb + 3, bb, 0, 1)
roots_outside('polar unit pole subwall, 0<q<1',
              (qq + 4) * (8*qq**2 + 43*qq + 14) * (40*qq**2 + 1163*qq + 4326), qq, 0, 1)
roots_outside('polar unit pole large spin, 1<q<4', 8*qq**2 - qq + 1, qq, 1, 4)
# 2D cells
positive_after('fast tie: q > b + 2, b > 0', bb + 2*qq - 2, {qq: b + 2 + s, bb: b})
positive_after('C/D small quadrupole: m > 1', (bb + 1) * (5*bb**2 + 16*bb + 8), {bb: 1 + s})
# C/D large: (b+1)(3b+2q)(q-b-2) with b>1, q<b, b+q>2: write q = 2 - b + r (r>0), b = 1 + s
E = (bb + 1) * (3*bb + 2*qq)
positive_after('C/D large quadrupole: (b+1)(3b+2q)', E, {qq: 2 - bb + r, bb: 1 + s})
positive_after('C/D large quadrupole: -(q-b-2), q<b', -(qq - bb - 2), {qq: bb - r, bb: b})
positive_after('polar small below wall: 0<m<1', (bb + 1)**2 * (bb + 4), {bb: b})
positive_after('polar small large spin: 0<m, q>1', 3*bb**2 + 7*bb*qq - 2*bb + 8*qq**2 - 8*qq, {qq: 1 + r, bb: b})
positive_after('polar large lower spin: m>1', (bb + 1)**2, {bb: 1 + s})
positive_after('polar large higher spin: q>m>1', 3*bb**2 + 7*bb*qq - 2*bb + 8*qq**2 - 8*qq, {qq: 1 + s + r, bb: 1 + s})
print('ALL', all(ok))
