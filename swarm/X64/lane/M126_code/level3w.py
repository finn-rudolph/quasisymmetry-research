"""
Level 3 via the W-equation:  W_1 = wF F_1 + wG G_1 determines c := Kb^2 C algebraically.
Then the H-equations (R) [z zb] and (Cx) [zb^2] become constraints on level-2 data.
Constants: hF;  omF := d_F log w, omG := d_G log w at the axis;  hFG = hF*omG, hGG = omF (divergence relation);
hFF free.  w0 = W on the axis = -2i (Kb g - K gb).
Run: python3 level3w.py
"""
import random
import dalg, nearaxis
from dalg import P, S, I
from nearaxis import build, Wseries
import level3
from level3 import rule, cj, K, Kb, g, gb, Q, Qb, hF, hFF

omF, omG = P.var('omF'), P.var('omG')
dalg.set_derivation(rule)
r = build(2)
W = Wseries(r, 2)
W0 = W.get(0, 0)
w0 = (-2 * I) * (Kb * g - K * gb)
assert (W0 - w0).is_zero()
assert W0.D().is_zero(), "W0 is not a first integral"
print("W0 = -2i(Kb g - K gb), and dW0/ds = 0 identically (level-2 conservation law): OK")

F1, G1 = r['F'].part(1), r['G'].part(1)
EW = W.part(1) - (w0 * omF) * F1 - (w0 * omG) * G1
ew01 = EW.get(0, 1)
C, Cb = P.var('C0'), P.var('Cb0')
print("\nW-equation, coefficient of zb:", ew01)
# linear in C: coefficient
a = ew01.coeff('C0', 1)
rest = ew01.coeff('C0', 0)
assert (ew01 - a * C - rest).is_zero() and 'Cb0' not in ew01.vars()
print("coefficient of C0:", a)
# a = -12 i Kb^2  =>  c := Kb^2 C = rest/(12 i) = -i rest/12
assert (a + 12 * I * Kb * Kb).is_zero()
c = (rest * (-I)) / 12          # c = Kb^2 * C
cb = cj(c)
print("\nc = Kb^2 C =", c)

# substitute into the H-equations.  (R): 12(C Kb Qb + Cb K Q) + R0 = 0 ; times |K|^2:
_, E2 = level3.level3()
sub = {'hFG': hF * omG, 'hGG': omF}
e11 = E2.get(1, 1).subs(sub)
e02 = E2.get(0, 2).subs(sub)
R0 = e11.coeff('C0', 0).coeff('Cb0', 0)
assert (e11 - (12 * C * Kb * Qb + 12 * Cb * K * Q + R0)).is_zero()
Rcon = 12 * (c * K * Qb + cb * Kb * Q) + K * Kb * R0            # = |K|^2 * (R)
# (Cx): 3 Kb C' + 6 C (gb - K Qb) + R2 = 0 ; times Kb^2:  3 Kb c' + 6 K Qb c + Kb^2 R2 = 0
R2 = e02.coeff('C0', 0).coeff('C1', 0)
assert (e02 - (3 * P.var('C1') * Kb + 6 * C * (gb - K * Qb) + R2)).is_zero()
Xcon = 3 * Kb * c.D() + 6 * K * Qb * c + Kb * Kb * R2
print("\n|K|^2 (R) after substitution: %d terms, variables %s" % (Rcon.nterms(), sorted(Rcon.vars())))
print("Kb^2 (Cx) after substitution: %d terms, variables %s" % (Xcon.nterms(), sorted(Xcon.vars())))
print("\nRcon =", Rcon)
print("\nXcon =", Xcon)
