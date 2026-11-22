# Last updated 2026-11-21 20:16 by X40
"""Bounded INPUT lattice versus saturated OUTPUT image on X39's low4 family.
Run only: swarm/sw run X40 swarm/X40/bounded_image.py h g s L
Uses X39's PDE engine; this is NOT an independent PDE check or actual stage9 arc.
"""
from pathlib import Path
src = Path('swarm/X39/moving_triangular.py').read_text()
assert src.count('bg0=(') == 1
src = src.replace('bg0=(', 'bg_saved=bg\nbg0=(')
exec(compile(src, 'X39 moving_triangular with saved background', 'exec'))

def saturate_columns(columns):
    pending = [list(c) for c in columns]
    saturated, pivots = [], []
    while pending:
        j = min(range(len(pending)), key=lambda j: min(val(f) for f in pending[j]))
        nu = min(val(f) for f in pending[j])
        if nu == 100000:
            break
        column = [f / a**nu for f in pending.pop(j)]
        row = next(i for i, f in enumerate(column) if at0(f))
        pivot = column[row]
        column = [f / pivot for f in column]
        saturated.append(column)
        pivots.append(row)
        pending = [[f - c[row]*p for f, p in zip(c, column)] for c in pending]
    return saturated, pivots

# Saturate in the domain coordinates BEFORE applying the residual map.
domain_columns = [[conv((v[0] if c == 0 else v[1][c-1]).get(m, 0))
                   for c, m in unks] for v in dirs]
bounded_basis, domain_pivots = saturate_columns(domain_columns)
K0 = Mat(len(unks), len(bounded_basis),
         [at0(c[i]) for i in range(len(unks)) for c in bounded_basis])
assert K0.rank() == len(dirs)
BK0=B0*K0
assert all(not BK0[i,j] for i in range(BK0.nrows()) for j in range(BK0.ncols()))
I_bounded = P0*K0

def joined_rank(*matrices):
    return Mat(len(mon), sum(M.ncols() for M in matrices),
               [M[i,j] for i in range(len(mon)) for M in matrices
                for j in range(M.ncols())]).rank()

assert joined_rank(I0, I_bounded) == I0.rank()
assert joined_rank(limit, I_bounded) == limit.rank()
log('BOUNDED INPUT LIMIT', 'kernel rank', K0.rank(),
    'image', I_bounded.rank(), 'crossing', I0.rank(),
    'saturated output', limit.rank(),
    'intersection', I0.rank()+limit.rank()-joined_rank(I0, limit))
log('BOUNDED IMAGE', repr(I_bounded.tolist()))

# Smith valuation exponents of P restricted to the regular kernel lattice.
chi,u = bg_saved
BB=E.grad(chi);FF=E.dot(BB,BB)
image_columns = [phi(E.assemble(unks, col)) for col in bounded_basis]
M = [[conv(c.get(m,0)) for c in image_columns] for m in mon]
exponents=[]
while M and M[0]:
    entries=[(val(f),i,j) for i,row in enumerate(M) for j,f in enumerate(row) if f]
    if not entries: break
    nu,i,j=min(entries)
    assert nu >= 0
    M[0],M[i]=M[i],M[0]
    for row in M: row[0],row[j]=row[j],row[0]
    pivot=M[0][0]
    M=[[M[i][j]-M[i][0]*M[0][j]/pivot
        for j in range(1,len(M[0]))] for i in range(1,len(M))]
    exponents.append(nu)
log('BOUNDED MAP SMITH VALUATIONS', exponents)
assert len(exponents)==limit.rank()
assert exponents.count(0)==I_bounded.rank()
log('BOUNDED AUDIT DONE')
