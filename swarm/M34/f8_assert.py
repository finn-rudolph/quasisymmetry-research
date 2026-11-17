"""Machine assertion of every table entry used in the proof of Lemma F0 (simple zero of g; theorem.md Sec. 2),
from the exact symbolic output of f0_fuchs.py --M 1 (j, h0, a2, a3, a4 indeterminates)."""
import sys
import sympy as sp
from f0lib import load
fn = sys.argv[1] if len(sys.argv) > 1 else 'swarm/M34/runs/s1_M1_K5_C5_NA4.pkl'
sd, rows, extra = load(fn)
j, h0, a2 = sd['j'], sd['h0'], sd['a2']
E = a2 + h0 + h0**3
assert sp.expand(extra['g'][0]) == 0 and sp.expand(extra['g'][1] + 4 * E) == 0, 'g_0 = 0, g_1 = -4E'
U = {}
def u(n):
    if n not in U:
        U[n] = sp.Symbol(n)
    return U[n]
def lf(eq, off, zero=()):
    """the row as a sympy expression in the unknowns, with the unknowns in `zero` set to 0"""
    return sum(c * u(n) for n, c in rows[(eq, off)].items() if n not in zero)
def same(x, y):
    return sp.expand(x - y) == 0
ok = True
def check(name, cond):
    global ok
    ok &= bool(cond)
    print('  %-70s %s' % (name, 'OK' if cond else 'FAILED'))
# 0. nothing below the leading orders
for eq, lo in (('R1_im', -1), ('T11_re', -1), ('T11_im', -1), ('D11_re', -1), ('D11_im', -2)):
    low = [o for (e, o) in rows if e == eq and o < lo]
    check('%s: all coefficients below X^(j%+d) vanish' % (eq, lo), all(not rows[(eq, o)] for o in low))
s0, s1, s2, nr0, nr1, ni0, ni1 = [u(n) for n in ('sig0', 'sig1', 'sig2', 'nr0', 'nr1', 'ni0', 'ni1')]
# Step A
check('R1[X^(j-1)] = 64 h0 j sig0', same(lf('R1_im', -1), 64 * h0 * j * s0))
check('T11_re[X^(j-1)] = -64 E j(j-1)[(64 h0^2 - 1) sig0 + 2 h0 (j+1)(j+2) nr0]',
      same(lf('T11_re', -1), -64 * E * j * (j - 1) * ((64 * h0**2 - 1) * s0 + 2 * h0 * (j + 1) * (j + 2) * nr0)))
check('T11_im[X^(j-1)] = -256 h0 E j (j-1) sig0', same(lf('T11_im', -1), -256 * h0 * E * j * (j - 1) * s0))
# Step B (sig0 = nr0 = 0)
Z = ('sig0', 'nr0')
check('R1[X^j] = 32 h0 (j+1) [(j+2) ni0 + 2 sig1]        (sig0 = nr0 = 0)',
      same(lf('R1_im', 0, Z), 32 * h0 * (j + 1) * ((j + 2) * ni0 + 2 * s1)))
t11re = lf('T11_re', 0, Z)
check('T11_re[X^j] involves only ni0, sig1, nr1', set(n for n in rows[('T11_re', 0)] if n not in Z) <= {'ni0', 'sig1', 'nr1'})
check('T11_re[X^j] = 128 h0 E j(j+1)(j+2)(j+3) (h0 ni0 - nr1)   (2 sig1 = -(j+2) ni0)',
      same(t11re.subs(s1, -(j + 2) * ni0 / 2), 128 * h0 * E * j * (j + 1) * (j + 2) * (j + 3) * (h0 * ni0 - nr1)))
# Step C
r1 = lf('R1_im', 1, Z); t11 = lf('T11_im', 1, Z)
check('R1[X^(j+1)], T11_im[X^(j+1)] involve only ni0, sig1, nr1, ni1, sig2',
      set(n for n in list(rows[('R1_im', 1)]) + list(rows[('T11_im', 1)]) if n not in Z) <= {'ni0', 'sig1', 'nr1', 'ni1', 'sig2'})
check('R1[X^(j+1)] as displayed in (iv)   (sig0 = nr0 = 0, 2 sig1 = -(j+2) ni0)',
      same(r1.subs(s1, -(j + 2) * ni0 / 2),
           -8 * (j + 2) * ((j + 3) * a2 + (j - 1) * h0**3 - (3 * j + 5) * h0) * ni0
           + 8 * (8 * h0**2 - 1) * (j + 2) * (j + 3) * (nr1 - h0 * ni0) + 32 * h0 * (j + 2) * ((j + 3) * ni1 + 2 * s2)))
comb = (t11 + 4 * E * (j + 1) * r1).subs({s1: -(j + 2) * ni0 / 2, nr1: h0 * ni0})
check('T11_im[X^(j+1)] + 4E(j+1) R1[X^(j+1)] = -32 (j+1)(j+2)(j+3) E^2 ni0',
      same(comb, -32 * (j + 1) * (j + 2) * (j + 3) * E**2 * ni0))
check('  i.e. = -2 g_1^2 (j+1)(j+2)(j+3) ni0', same(comb, -2 * extra['g'][1]**2 * (j + 1) * (j + 2) * (j + 3) * ni0))
# ---- the case h0 = 0 (the table is polynomial in h0: specialise)
print(' case h0 = 0 (E = a2):')
def at0(e):
    return sp.expand(e).subs(h0, 0)
nr1s = u('nr1')
check('T11_re[X^(j-1)] = 64 E j (j-1) sig0                          (h0 = 0)', same(at0(lf('T11_re', -1)), 64 * a2 * j * (j - 1) * s0))
check('R1[X^j] = -8 (j+1)(j+2) nr0                     (h0 = 0, sig0 = 0)', same(at0(lf('R1_im', 0, ('sig0',))), -8 * (j + 1) * (j + 2) * nr0))
check('T11_re[X^j] = 32 E j (j+1) [(j+2) ni0 + 2 sig1]    (h0 = 0, sig0 = nr0 = 0)',
      same(at0(t11re), 32 * a2 * j * (j + 1) * ((j + 2) * ni0 + 2 * s1)))
check('R1[X^(j+1)] = -8 (j+2)(j+3) (nr1 + E ni0)          (h0 = 0, 2 sig1 = -(j+2) ni0)',
      same(at0(r1.subs(s1, -(j + 2) * ni0 / 2)), -8 * (j + 2) * (j + 3) * (nr1s + a2 * ni0)))
check('T11_im[X^(j+1)] = -32 E^2 (j+1)(j+2)(j+3) ni0      (h0 = 0, and nr1 = -E ni0)',
      same(at0(t11.subs({s1: -(j + 2) * ni0 / 2})).subs(nr1s, -a2 * ni0), -32 * a2**2 * (j + 1) * (j + 2) * (j + 3) * ni0))
# general h0: the unified statements used in the proof
om = sp.Symbol('om')
t_gen = sp.expand(t11re.subs(s1, (om - (j + 2) * ni0) / 2))
check('T11_re[X^j] = E j(j+1) {128 h0 (j+2)(j+3)(h0 ni0 - nr1) - 32 (64 h0^2 - 1) om},  om := (j+2) ni0 + 2 sig1',
      same(t_gen, E * j * (j + 1) * (128 * h0 * (j + 2) * (j + 3) * (h0 * ni0 - nr1) - 32 * (64 * h0**2 - 1) * om)))
check('R1[X^j] = 8 (8 h0^2 - 1)(j+1)(j+2) nr0 + 32 h0 (j+1) om      (sig0 = 0)',
      same(lf('R1_im', 0, ('sig0',)).subs(s1, (om - (j + 2) * ni0) / 2), 8 * (8 * h0**2 - 1) * (j + 1) * (j + 2) * nr0 + 32 * h0 * (j + 1) * om))
# the displayed entries do not depend on a3, a4
hi = set(v for n, v in sd.items() if n[0] == 'a' and n != 'a2')
for nm, e in (('R1[j]', lf('R1_im', 0, Z)), ('T11_re[j]', t11re), ('combination', comb), ('R1[j+1]', r1)):
    check('%s free of a3, a4, ... (%d symbolic a_i in this table)' % (nm, len(hi)), not (hi & sp.expand(e).free_symbols))
print('ALL OK' if ok else 'FAILED')
