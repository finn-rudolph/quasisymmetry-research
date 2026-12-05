"""Exact Laurent coefficients at one pole of P^2+T^2=A, including A=0."""

from math import comb

import sympy as s
from flint import fmpq

from cc_jets import CCJets
from conic import tosym, A, b20, b02, b11, pp, B
from puiseux import symbols, k, n, J, I


def product(E, a, b, size):
    return [E.red(sum((a[i]*b[j-i] for i in range(j+1)), E.zero)) for j in range(size)]


def conic_jets(E, size):
    # q=1/P, T=J/q + h, h=(J/q)(sqrt(1-A q^2)-1).  Dq is regular.
    g = E.g
    size += E.last
    h = [E.zero for _ in range(size)]
    for j in range(1, size//2+1):
        h[2*j-1] = -g['J']*g['A']**j*fmpq(comb(2*j,j), (2*j-1)*4**j)
    v = -2*g['nu']*g['L']**2
    dq = [E.zero for _ in range(size)]
    dq[:3] = [-E.one, v*g['J'], -g['nu']**2*(1-g['L']**4)]
    for l in range(size-2):
        dq[l+2] += v*h[l]
    out = [h]
    for j in range(E.last):
        dh = [(l+1)*out[-1][l+1] for l in range(len(out[-1])-1)]
        out.append(product(E, dh, dq, len(dh)))
    return out


def pole_coefficients(E, row, order):
    """Return coefficients at x^d for leading d down through d-order.

    All h jets are regular in 1/x.  Include every term whose x-degree can
    contribute, even when a nominal leading coefficient cancels.
    """
    ix = E.idx['x']
    ids = [E.idx[v] for v in E.jets]
    top = int(row.degrees()[ix])
    groups = {}
    for m, c in row.to_dict().items():
        d = int(m[ix])
        if d < top-order:
            continue
        powers = tuple(int(m[i]) for i in ids)
        mm = list(m)
        for i in [ix, *ids]:
            mm[i] = 0
        groups.setdefault((d, powers), {})[tuple(mm)] = c
    jet = conic_jets(E, order+1)
    out = {d: E.zero for d in range(top-order, top+1)}
    for (d, powers), terms in groups.items():
        length = d-(top-order)+1
        ser = [E.one] + [E.zero]*(length-1)
        for j, e in enumerate(powers):
            for _ in range(e):
                ser = product(E, ser, jet[j], length)
        coeff = E.ctx.from_dict(terms)
        for l, c in enumerate(ser):
            out[d-l] += coeff*c
    return {d: E.red(p) for d, p in sorted(out.items(), reverse=True)}


def main():
    E = CCJets('iso', extra=['A'])
    vals = symbols(E)
    vals.update(I2=s.Symbol('I2'), J=s.I, b11=-s.I*s.Symbol('b')*k**2)
    for name, row in E.rows():
        co = pole_coefficients(E, row, 5)
        print(name, flush=True)
        for d, p in co.items():
            e = s.expand(tosym(E, p, vals).subs(b20, (B+2*b02-pp)/4))
            if len(s.Add.make_args(e)) < 32:
                print(f'  {d}  {s.factor(e)}', flush=True)
            else:
                print(f'  {d}  {len(s.Add.make_args(e))} terms', flush=True)


if __name__ == '__main__':
    main()
