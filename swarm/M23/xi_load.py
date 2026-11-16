"""Load the reduced third-order polynomials saved by xi.py into Engine3's ring."""
from flint import fmpq
from engine3 import Engine3
import re

def load(path='swarm/M23/runs/xi_polys.txt'):
    E = Engine3()
    polys = {}
    gens = E.g
    for line in open(path):
        if line.startswith('#') or '=' not in line:
            continue
        name, expr = line.split(' = ', 1)
        polys[name.strip()] = parse(E, expr.strip())
    return E, polys

def parse(E, s):
    """Parse flint's string form of an fmpq_mpoly (sum of terms c*x^e*...)."""
    ctx = E.ctx
    s = s.replace(' - ', ' + -').strip()
    d = {}
    n = len(E.names)
    for term in s.split(' + '):
        term = term.strip()
        if not term:
            continue
        sign = 1
        if term.startswith('-'):
            sign = -1
            term = term[1:]
        coef = fmpq(1)
        mon = [0] * n
        for fac in term.split('*'):
            if re.fullmatch(r'\d+(/\d+)?', fac):
                if '/' in fac:
                    a, b = fac.split('/')
                    coef *= fmpq(int(a), int(b))
                else:
                    coef *= int(fac)
            else:
                if '^' in fac:
                    nm, e = fac.split('^')
                    mon[E.idx[nm]] += int(e)
                else:
                    mon[E.idx[fac]] += 1
        key = tuple(mon)
        d[key] = d.get(key, fmpq(0)) + sign * coef
    return ctx.from_dict(d)

if __name__ == '__main__':
    E, polys = load()
    for k, p in polys.items():
        print(k, len(p))
