"""Split the last two curl computations before expanding the lower solves."""
import re
from flint import fmpq_mpoly_ctx
from four import names, val, raw, unit, one, expr

atoms = sorted(k for k in val if re.fullmatch('D?[WNL].*|Df|Dg', k))
full = names + atoms
c = fmpq_mpoly_ctx.get(tuple(full))
z = dict(zip(full, c.gens()))
w, v, y = z['w'], z['v'], z['y0']
dct = dict(z, h=c.constant(1), d3=c.constant(0), j=c.constant(0), Ds=-1 - 2 * y * v, t=y + z['I'])


def collect(k):
    # Distinct symbols for the input coefficients and their derivatives. Apply the
    # tilt and L specializations and combine coefficients *before* substituting jets.
    p = expr(raw[k], dct)
    return divmod(p, w * v - 1)


def substitute(a):
    return a.compose(*(val[k] for k in full), ctx=one.context())


def deps(a):
    return [k for k, e in zip(full, a.degrees()) if k in atoms and e]


def high_part(a):
    """The terms containing a degree-four coefficient or a differentiated cubic."""
    terms = {}
    for mon, t in a.terms():
        if any(j and re.match('D?[WNL]4|D[WNL]3', n) for n, j in zip(full, mon)):
            terms[mon] = t
    return c.from_dict(terms)


def reduced(a):
    return divmod(substitute(a), unit)

if __name__ == '__main__':
    for k in ('R42', 'R43'):
        q, r = collect(k)
        assert reduced(r)[1] == val[k]
        print(k, 'collected', len(r), 'cofactor', len(q), 'substituted', len(substitute(r)))
