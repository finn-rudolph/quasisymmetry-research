"""Claim 3, second part, lean version: the paper's explicit amplitudes (refs/equilibria_arbitrary_field_periods.tex
l. 195-213) satisfy the relations used in the generic part of claim3_field_periods.py, for each family, N symbolic.

Power laws are compared through exponents of rho and rho0 (log-derivatives), so no general simplify is needed.
The axis condition is checked generically: with rho A' = m1 A, rho B' = -m3 B and rho (D_- C2)' = -N D_- C2,
    d_rho E(rho, 0) = 0  <=>  C2^2 = (A + B)(m1 A - m3 B) D_- / (m2^3 D_+)   (the paper's radicand, l. 211),
because N D_- + rho D_-' = m2 D_+ identically.
"""
import sys
import sympy as sp

sys.stdout.reconfigure(line_buffering=True)
N = sp.Symbol('N', positive=True, integer=True)
rho, rho0 = sp.symbols('rho rho_0', positive=True)
lr, lr0 = sp.symbols('lr lr0', real=True)      # log rho, log rho0
FAIL = []


def report(name, ok):
    print(f'[{"OK" if ok else "FAIL"}] {name}')
    if not ok:
        FAIL.append(name)


def logform(e):
    """log of a positive monomial in rho, rho0 (and constants), expanded in lr = log rho, lr0 = log rho0."""
    return sp.expand(sp.expand_log(sp.log(e), force=True).subs({sp.log(rho): lr, sp.log(rho0): lr0}))


for kk, sgn, cond in [(1, 1, 'N >= 1'), (0, -1, 'N >= 2'), (-1, -1, 'N >= 3')]:
    m1, m2, m3 = 1 + (kk - 1) * N, 1 + kk * N, 1 + (kk + 1) * N
    absm1 = sgn * m1
    print(f'--- k = {kk} ({cond}): (m1, m2, m3) = ({m1}, {m2}, {m3}), |m1| = {absm1}')
    C1 = sgn * rho0 / m1**2 * (rho / rho0)**m1
    C3 = rho0 / m3**2 * (rho0 / rho)**m3
    C5 = 2 * rho0 / (N * sp.sqrt(absm1 * m3)) * (rho0 / rho)**N
    a, b = m1 * C1, m3 * C3
    # a = rho0 (rho/rho0)^m1 / |m1| exactly (sgn/m1 = 1/|m1|)
    report('a = m1 C1 = rho0 (rho/rho0)^m1 / |m1| > 0', sp.simplify(sgn * m1 / m1**2 - 1 / absm1) == 0)
    report('b = m3 C3 = rho0 (rho0/rho)^m3 / m3 > 0', sp.simplify(m3 * (1 / m3**2) - 1 / m3) == 0)
    report("rho C1' = m1 C1", sp.simplify(sp.diff(logform(C1 * sgn), lr) - m1) == 0)
    report("rho C3' = -m3 C3", sp.simplify(sp.diff(logform(C3), lr) + m3) == 0)
    report("rho C5' = -N C5", sp.simplify(sp.diff(logform(C5), lr) + N) == 0)
    T = sp.Symbol('T', positive=True)          # T = rho / rho0
    ratio = (N**2 * C5**2 / 4 / (a * b)).subs(rho, rho0 * T)
    ratio = sp.simplify(sp.powsimp(sp.expand_power_base(ratio, force=True), force=True))
    report(f'N^2 C5^2/4 = ab   (ratio simplifies to {ratio})', ratio == 1)

# generic axis identity
A, B, m1s, m2s, m3s, Ns = sp.symbols('A B m1 m2 m3 N_')
subsm = {m1s: m2s - Ns, m3s: m2s + Ns}
Dp = (m1s + m2s) * A + (m3s + m2s) * B
Dm = (m1s + m2s) * A - (m3s + m2s) * B
rDm = (m1s + m2s) * m1s * A + (m3s + m2s) * m3s * B           # rho D_-' (rho A' = m1 A, rho B' = -m3 B)
report('N D_- + rho D_-\' = m2 D_+ (with m1 = m2 - N, m3 = m2 + N)', sp.expand((Ns * Dm + rDm - m2s * Dp).subs(subsm)) == 0)
# d_rho E(rho,0) * rho = 2 (A+B)(m1 A - m3 B) + 2 m2^2 C2^2 (-N - rho D_-'/D_-); solve for C2^2
X = sp.Symbol('X')
sol = sp.solve(sp.Eq(2 * (A + B) * (m1s * A - m3s * B) + 2 * m2s**2 * X * (-Ns - rDm / Dm), 0), X)
rad = (A + B) * (m1s * A - m3s * B) * Dm / (m2s**3 * Dp)
report('axis: d_rho E(rho,0) = 0 <=> C2^2 = (m1C1 + m3C3)(m1^2C1 - m3^2C3) D_- / (m2^3 D_+)  (paper l. 211)',
       len(sol) == 1 and sp.simplify((sol[0] - rad).subs(subsm)) == 0)
print('   note: m1^2 C1 - m3^2 C3 = m1 a - m3 b and m1 C1 + m3 C3 = a + b')

print()
if FAIL:
    print('FAILED:', FAIL)
    sys.exit(1)
print('ALL CHECKS PASSED')
