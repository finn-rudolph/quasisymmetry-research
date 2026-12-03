"""M136: slope order 4. Symbolically (sympy, Q2, Q3 left as symbols): on KC1 = KC2 = KC3 = 0,
D^4 a = 4 i gam (Q3 + 8 bet (2 bet - gam)^3) at Fix. Here Q3 at Fix (the field's D Q2, build_l5.py dump 'Qfix')
is compared with KC4 = J' at Fix on stratum 4 (hF, rho, hFF substituted as in stratum.py), mod 65537."""
import pickle, sys
from flint import nmod_mpoly_ctx
dd = pickle.load(open(sys.argv[1], 'rb'))
names = dd['names']; p = dd['p']
ctx = nmod_mpoly_ctx.get(names, modulus=p); G = ctx.gens(); ix = {n: i for i, n in enumerate(names)}
gam, bet = G[0], G[1]
from sympy import sqrt_mod
I = int(sqrt_mod(-1, p)); I = min(I, p - I)
KC = [ctx.from_dict(f) for f in dd['KC']]
q3, e3 = dd['Qfix'][3]; q3 = ctx.from_dict(q3)     # Q3 at Fix = q3 / (bet^e3 * unit const absorbed by fix())
# fix() divides by the constant (I)^c (-I)^e and returns the bet exponent; so Q3|Fix = q3 / bet^e3
expr = q3 + 8 * bet * (2 * bet - gam) ** 3 * bet ** e3          # (Q3 + 8 bet (2 bet - gam)^3) * bet^e3


def strip(f):
    d = f.to_dict(); m0 = [min(e[i] for e in d) for i in range(2)]
    return ctx.from_dict({(e[0] - m0[0], e[1] - m0[1]) + e[2:]: c for e, c in d.items()})


for i, var in enumerate(('hF', 'rho', 'hFF')):
    kc = strip(KC[i]); jv = ix[var]; cf = kc.derivative(jv)
    assert kc.degrees()[jv] == 1 and len(cf) == 1
    num, den = -(kc - cf * G[jv]), cf
    D_ = max(expr.degrees()[jv], KC[3].degrees()[jv])
    sub = lambda f: sum((ctx.from_dict({tuple(0 if t == jv else x for t, x in enumerate(e)): c}) * num ** e[jv] * den ** (D_ - e[jv]) for e, c in f.to_dict().items()), ctx.constant(0))
    expr, KC = sub(expr), [sub(f) for f in KC]
k4 = strip(KC[3]); ex = strip(expr)
q, r = divmod(ex, k4)
print('Q3 at Fix: %d terms; on S4: (Q3 + 8 bet (2 bet - gam)^3) / KC4 = %s, remainder zero: %s' % (len(q3), q if r.is_zero() else '-', r.is_zero()))
