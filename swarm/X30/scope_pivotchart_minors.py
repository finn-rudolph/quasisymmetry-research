"""Guard-complete pressure reduction of the w=y-1 augmented minors.

All divisions remove only x,y,y-1,y-3 and nonzero rational constants.
Pressure pseudo-division records exact polynomial identities. No solve
is asserted. Run through swarm/sw run X30 in an assigned compute slot.
"""
import argparse
import gzip
import itertools
import json
import math
import time
from pathlib import Path

from flint import fmpq, fmpq_mpoly, fmpq_mpoly_ctx

parser = argparse.ArgumentParser()
parser.add_argument('--all-minors', action='store_true')
args = parser.parse_args()
start = time.time()
prefix = 'swarm/X30/runs/scope_pivotchart_minors'
source = 'swarm/X30/runs/scope_pivotchart_system.json.gz'
data = json.loads(gzip.decompress(Path(source).read_bytes()))
names = ['x', 'y', 'p', 'K2', 'T']
ctx = fmpq_mpoly_ctx.get(names, ordering='lex')
x, y, p, K2, T = ctx.gens()
zero, one = ctx.constant(0), ctx.constant(1)
guards = [x, y, y-1, y-3]
polys = [fmpq_mpoly(rec['equation'], ctx) for rec in data['equations']]
F = polys[0]


def coefficient(poly, variable, power):
    result = {}
    for monomial, c in zip(poly.monoms(), poly.coeffs()):
        if monomial[variable] == power:
            m = list(monomial)
            m[variable] = 0
            result[tuple(m)] = c
    return ctx.from_dict(result)


def degree(poly, variable):
    return max((m[variable] for m in poly.monoms()), default=-1)


assert degree(F, 2) == 2 and degree(F, 3) == 0 and degree(F, 4) == 0
leading = coefficient(F, 2, 2)
assert leading == -32*x*y**5*(y-1)


def pressure_remainder(poly):
    """Return scale*poly=quotient*F+remainder, deg_p remainder<2."""
    remainder, quotient, scale = poly, zero, one
    while degree(remainder, 2) >= 2:
        d = degree(remainder, 2)
        term = coefficient(remainder, 2, d) * p**(d-2)
        quotient = leading*quotient+term
        remainder = leading*remainder-term*F
        scale *= leading
    assert scale*poly == quotient*F+remainder
    return remainder, quotient, scale


def primitive(poly):
    assert poly
    powers = [0]*len(guards)
    original = poly
    for j, factor in enumerate(guards):
        while True:
            q, r = divmod(poly, factor)
            if r:
                break
            poly = q
            powers[j] += 1
    lcm = math.lcm(*(int(c.q) for c in poly.coeffs()))
    poly *= lcm
    content = math.gcd(*(abs(int(c.p)) for c in poly.coeffs()))
    if poly.coeffs()[0] < 0:
        content = -content
    poly /= content
    factor = ctx.constant(fmpq(content, lcm))
    for g, power in zip(guards, powers):
        factor *= g**power
    assert original == factor*poly
    return poly, factor, powers, str(fmpq(content, lcm))


row_records, rows = [], []
for index, row in enumerate(polys[1:]):
    assert all(m[3]+m[4] <= 1 for m in row.monoms())
    remainder, quotient, scale = pressure_remainder(row)
    reduced, factor, powers, content = primitive(remainder)
    row_records.append({'index': index, 'reduced': str(reduced),
                        'quotient': str(quotient), 'scale': str(scale),
                        'removed_factor': str(factor), 'guard_powers': powers,
                        'rational_content': content})
    rowparts = [coefficient(reduced, 3, 1), coefficient(reduced, 4, 1),
                coefficient(coefficient(reduced, 3, 0), 4, 0)]
    assert reduced == rowparts[0]*K2+rowparts[1]*T+rowparts[2]
    rows.append(rowparts)
    print('row', index, 'terms', len(reduced), 'p_degree', degree(reduced, 2), flush=True)

selected = list(itertools.combinations(range(6), 3)) if args.all_minors else [(0,1,2),(0,1,3),(0,1,4),(0,2,3)]
minor_records, affine = [], []
for ids in selected:
    determinant = zero
    for perm in itertools.permutations(range(3)):
        parity = sum(perm[i] > perm[j] for i in range(3) for j in range(i+1,3))
        term = ctx.constant((-1)**parity)
        for i, j in enumerate(perm):
            term *= rows[ids[i]][j]
        determinant += term
    remainder, quotient, scale = pressure_remainder(determinant)
    if remainder:
        reduced, factor, powers, content = primitive(remainder)
    else:
        reduced, factor, powers, content = zero, one, [0]*4, '1'
    minor_records.append({'rows': list(ids), 'polynomial': str(reduced),
                          'quotient': str(quotient), 'scale': str(scale),
                          'removed_factor': str(factor), 'guard_powers': powers,
                          'rational_content': content})
    affine.append((coefficient(reduced, 2, 1), coefficient(reduced, 2, 0)))
    print('minor', ids, 'terms', len(reduced),
          'degrees', [degree(reduced, j) for j in range(3)], flush=True)

elimination = []
F1, F0 = coefficient(F, 2, 1), coefficient(F, 2, 0)
for i, (a, b) in enumerate(affine):
    r = leading*b*b-F1*a*b+F0*a*a
    if r:
        reduced, factor, powers, content = primitive(r)
        elimination.append({'type': 'quadratic-linear', 'minor': i,
                            'polynomial': str(reduced), 'removed_factor': str(factor)})
for i, j in itertools.combinations(range(len(affine)), 2):
    a, b = affine[i]
    c, d = affine[j]
    r = a*d-b*c
    if r:
        reduced, factor, powers, content = primitive(r)
        elimination.append({'type': 'linear-linear', 'minors': [i,j],
                            'polynomial': str(reduced), 'removed_factor': str(factor)})

record = {'source': source, 'variables': names, 'guard_factors': ['x','y','y-1','y-3'],
          'pressure_polynomial': str(F), 'pressure_leading': str(leading),
          'row_reductions': row_records, 'minor_reductions': minor_records,
          'xy_elimination': elimination, 'seconds': time.time()-start,
          'evidence': 'exact necessary polynomial identities; no exclusion yet'}
blob = gzip.compress(json.dumps(record, separators=(',',':')).encode(), mtime=0)
assert len(blob) < 2_000_000, len(blob)
Path(prefix+'.json.gz').write_bytes(blob)
guard = 'sat*x*y^3-4*sat*x*y^2+3*sat*x*y-1'
for suffix, variables, equations in [
    ('_pressure', 'sat,p,y,x', [str(F)]+[rec['polynomial'] for rec in minor_records]),
    ('_xy', 'sat,y,x', [rec['polynomial'] for rec in elimination])]:
    text = variables+'\n0\n'+',\n'.join(equations+[guard])+'\n'
    assert len(text.encode()) < 2_000_000, len(text)
    Path(prefix+suffix+'.ms').write_text(text)
print('EXACT PIVOT-CHART NECESSARY ELIMINATION EXPORTED', len(elimination),
      'xy polynomials', len(blob), 'compressed bytes', time.time()-start, 'seconds', flush=True)
