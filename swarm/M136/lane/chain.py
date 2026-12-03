"""M136: the chain of strata of the level-5 W system along the Killing conditions (top rung, mod p).
Stratum j: KC1 = ... = KC_(j-1) = 0 imposed by substitution (hF, rho, hFF, lGG in turn; each KC_i is affine in its
variable with a unit coefficient (a constant times a monomial in gam, bet) once the earlier ones are imposed).
On stratum j: the coefficient parts (columns mFFF, mFGG) of rows 1..N compared with row 0: the first row r whose
2x2 minor with row 0 is not identically zero is the pivot; rows before it are proportional to row 0 and give pure
conditions E_i (the m-free combination). Prints the factorisation of each pivot minor."""
import pickle, sys
from flint import nmod_mpoly_ctx
dd = pickle.load(open(sys.argv[1], 'rb'))
names = dd['names']; p = dd['p']
ctx = nmod_mpoly_ctx.get(names, modulus=p)
G = ctx.gens(); ix = {n: i for i, n in enumerate(names)}
gam, bet = G[0], G[1]
KC = [ctx.from_dict(f) for f in dd['KC']]
NR = max(dd['rows'])
rows = {k: [ctx.from_dict(x) for x in dd['rows'][k]] for k in range(NR + 1)}


def subst(f, var, num, den, D=None):
    """f(var = num/den) * den^D, D >= deg_var(f) (default: deg_var(f)); one D per row keeps rows proportional"""
    j = ix[var]
    if D is None:
        D = f.degrees()[j]
    if f.degrees()[j] == 0:
        return f * den ** D
    parts = {}
    for e, c in f.to_dict().items():
        k = e[j]
        ee = tuple(0 if i == j else x for i, x in enumerate(e))
        parts.setdefault(k, {})[ee] = c
    out = ctx.constant(0)
    for k, dct in parts.items():
        out += ctx.from_dict(dct) * num ** k * den ** (D - k)
    return out


def strip_units(f):
    """remove the monomial content in gam, bet and the constant factor"""
    d = f.to_dict()
    m0 = [min(e[i] for e in d) for i in range(2)]
    g = ctx.from_dict({(e[0] - m0[0], e[1] - m0[1]) + e[2:]: c for e, c in d.items()})
    return g


def fstr(f):
    c, fs = f.factor()
    return ' * '.join('(%s)^%d' % (str(g) if len(g) <= 12 else '[%d terms, deg %d]' % (len(g), g.total_degree()), e)
                      for g, e in fs)


cur_rows = dict(rows); cur_KC = list(KC)
for j, var in enumerate(('hF', 'rho', 'hFF', 'lGG', None)):
    print('== stratum %d: KC1..KC%d = 0 imposed' % (j + 1, j))
    r0 = cur_rows[0]
    for r in range(1, NR + 1):
        mu = r0[0] * cur_rows[r][1] - r0[1] * cur_rows[r][0]
        if mu.is_zero():
            q, rem = divmod(cur_rows[r][0], r0[0])
            E = cur_rows[r][2] - q * r0[2] if rem.is_zero() else None
            print('   row %d: proportional to row 0 (factor %s); pure condition E: %s' % (
                r, q if rem.is_zero() else '(not polynomial)', '%d terms, deg %d' % (len(E), E.total_degree()) if E is not None else '?'))
        else:
            print('   pivot row %d: minor with row 0 = %s' % (r, fstr(mu)))
            break
    if var is None:
        break
    kc = strip_units(cur_KC[j])
    jv = ix[var]
    assert kc.degrees()[jv] == 1, (var, kc.degrees())
    coef = kc.derivative(jv)
    rest = kc - coef * G[jv]
    print('   KC%d (units stripped) = (%s) * %s + [%d terms]' % (j + 1, coef, var, len(rest)))
    assert len(coef) == 1, 'coefficient not a monomial'
    num, den = -rest, coef
    new = {}
    for k, v in cur_rows.items():
        D = max(x.degrees()[jv] for x in v)
        new[k] = [subst(x, var, num, den, D) for x in v]
    cur_rows = new
    cur_KC = [subst(f, var, num, den) for f in cur_KC]
