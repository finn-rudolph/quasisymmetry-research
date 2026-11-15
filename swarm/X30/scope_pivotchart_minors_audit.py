"""Replay the pressure-reduction identities independently of their producer."""
import gzip
import json
import time
from pathlib import Path

from flint import fmpq_mpoly, fmpq_mpoly_ctx

start = time.time()
prefix = 'swarm/X30/runs/scope_pivotchart_minors'
data = json.loads(gzip.decompress(Path(prefix+'.json.gz').read_bytes()))
source = json.loads(gzip.decompress(Path(data['source']).read_bytes()))
names = ['p','T','K2','y','x']
ctx = fmpq_mpoly_ctx.get(names, ordering='degrevlex')
p, T, K2, y, x = ctx.gens()
one = ctx.constant(1)
guards = [x,y,y-1,y-3]


def poly(text):
    return fmpq_mpoly(text, ctx)


def coeff(f, variable, exponent):
    i = names.index(variable)
    result = {}
    for m, c in zip(f.monoms(), f.coeffs()):
        if m[i] == exponent:
            q = list(m)
            q[i] = 0
            result[tuple(q)] = c
    return ctx.from_dict(result)


def unit(f):
    assert f
    for g in guards:
        while True:
            q, r = divmod(f,g)
            if r:
                break
            f = q
    assert len(f) == 1 and f.monoms()[0] == (0,)*len(names), str(f)


F = poly(source['equations'][0]['equation'])
assert F == poly(data['pressure_polynomial'])
L = coeff(F,'p',2)
assert L == -32*x*y**5*(y-1) == poly(data['pressure_leading'])
assert all(m[0] <= 2 and m[1] == m[2] == 0 for m in F.monoms())
rows = []
for i, record in enumerate(data['row_reductions']):
    original = poly(source['equations'][i+1]['equation'])
    reduced = poly(record['reduced'])
    scale, removed = poly(record['scale']), poly(record['removed_factor'])
    unit(scale)
    unit(removed)
    assert scale*original == poly(record['quotient'])*F+removed*reduced
    assert all(m[0] <= 1 and m[1]+m[2] <= 1 for m in reduced.monoms())
    a, b = coeff(reduced,'K2',1), coeff(reduced,'T',1)
    c = reduced-a*K2-b*T
    assert all(m[1] == m[2] == 0 for v in (a,b,c) for m in v.monoms())
    rows.append([a,b,c])
affine = []
for record in data['minor_reductions']:
    a,b,c = [rows[i] for i in record['rows']]
    determinant = a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
    reduced = poly(record['polynomial'])
    scale, removed = poly(record['scale']), poly(record['removed_factor'])
    unit(scale)
    unit(removed)
    assert scale*determinant == poly(record['quotient'])*F+removed*reduced
    assert all(m[0] <= 1 and m[1] == m[2] == 0 for m in reduced.monoms())
    affine.append((coeff(reduced,'p',1),coeff(reduced,'p',0)))
F1,F0 = coeff(F,'p',1),coeff(F,'p',0)
for record in data['xy_elimination']:
    reduced, removed = poly(record['polynomial']),poly(record['removed_factor'])
    unit(removed)
    assert all(m[0] == m[1] == m[2] == 0 for m in reduced.monoms())
    if record['type'] == 'quadratic-linear':
        a,b = affine[record['minor']]
        expected = L*b*b-F1*a*b+F0*a*a
    else:
        i,j = record['minors']
        a,b = affine[i]
        c,d = affine[j]
        expected = a*d-b*c
    assert expected == removed*reduced
out = {'verified':True,'row_identities':len(rows),'minor_identities':len(affine),
       'xy_eliminants':len(data['xy_elimination']),'all_removed_factors_are_declared_units':True,
       'seconds':time.time()-start}
Path(prefix+'_audit.json').write_text(json.dumps(out,indent=2)+'\n')
print('EXACT PIVOT PRESSURE REDUCTION AUDIT PASS',out,flush=True)
