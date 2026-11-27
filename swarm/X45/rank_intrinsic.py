# Last updated 2026-11-26 22:49 by X45
"""Coordinate-free rank on g=0 using M103/M63's Cartesian definition engine, without M56/M40 rows."""
from copy import copy
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from flint import fmpq
from math import gcd

with redirect_stdout(StringIO()):
    source = Path('swarm/M103/review/ref_g0_cge2.py')
    a = {}
    try:
        exec(compile(source.read_text(), str(source), 'exec'), a)
    except SystemExit as end:
        assert end.code == 0
lev = a['LV']
lev[6] = a['Level'](6)
for n in range(7,10):
    R=lev[n].R
    assert all(int(R[i,j].q)%65521 for i in range(R.nrows()) for j in range(R.ncols()))
print("All three symbol sections and consistency matrices are integral at 65521.")
Z,O,BG = a['ZERO'],a['ONE'],a['BG']
C = a['ctx']
names = a['VARS']
def compatibility(el, n):
    dc,du=el
    col={}
    for j in range(n+1,10):
        T=lev[j]
        rhs={k:-v for k,v in a['rows_at'](a['Lin'](BG,dc,du),j).items()}
        # Keep every consistency equation of the overdetermined symbol as an output.
        for k in set(rhs)-set(T.rowkeys):
            col[j,k]=rhs.pop(k)
        for i in T.left:
            value=sum((T.R[i,T.nc+T.rowkeys[k]]*v for k,v in rhs.items() if T.R[i,T.nc+T.rowkeys[k]]),Z)
            if value:
                col[j,i]=value
        if j<9:
            section=copy(T)
            section.left=[]
            pc,pu=section.solve(rhs)
            dc=dc+pc
            du=[u+v for u,v in zip(du,pu)]
    return col


cols=[]
for j in (6,7,8):
    n=len(lev[j].free)
    for i in range(n):
        cols.append(compatibility(lev[j].kernel([O if i==k else Z for k in range(n)]),j))
keys=sorted(set().union(*(set(c) for c in cols)),key=str)
mat=[[c.get(k,Z) for c in cols] for k in keys]
ih,is_=names.index('h'),names.index('s')
def unit(f):
    if len(f)!=1:
        return False
    (m,c),=f.to_dict().items()
    return sum(m)==m[ih]+m[is_] and int(c.p)%65521 and int(c.q)%65521

def unit_summary(f):
    (m,c),=f.to_dict().items()
    return (int(c.p)*pow(int(c.q),-1,65521)%65521,m[ih],m[is_])

def strip(row):
    nz=[e for f in row for e in f.monoms()]
    if not nz:
        return row
    mh=min(m[ih] for m in nz)
    ms=min(m[is_] for m in nz)
    return [f/(a['h']**mh*a['s']**ms) for f in row]

for j in range(12):
    cand=[(sum(len(f) for f in row),i,k) for i,row in enumerate(mat) for k,v in enumerate(row) if unit(v)]
    assert cand, j
    _,i,k=min(cand)
    row=mat.pop(i)
    pv=row[k]
    print('pivot (coefficient mod p, h exponent, s exponent)',j+1,unit_summary(pv),flush=True)
    mat=[strip([pv*f-r[k]*w for ix,(f,w) in enumerate(zip(r,row)) if ix!=k]) for r in mat]
# W_x from the actual field definition. Only degree <=1 is needed after the gradients.
D=a['G']['D']; dot=a['G']['dot']; grad=a['G']['grad']; deg=a['G']['deg_part']
B=grad(BG[0])
trunc=lambda f, top: sum((deg(f,i) for i in range(top+1)),Z)
F=trunc(dot(B,B),3)
G=trunc(dot(B,grad(F)),2)
u=grad(F); w=grad(G)
W=dot(B,[u[(i+1)%3]*w[(i+2)%3]-u[(i+2)%3]*w[(i+1)%3] for i in range(3)])
kap=15*deg(D(W,0),0)
print('15 W_x:',kap)
mat=[[divmod(f,kap) for f in row] for row in mat]
assert all(not rem for row in mat for q,rem in row)
mat=[[q for q,rem in row] for row in mat]
i,k=next((i,k) for i,row in enumerate(mat) for k,f in enumerate(row) if unit(f))
print('residual / (15 W_x): unit entry',unit_summary(mat[i][k]))
assert all(mat[i][k]*r[l] == r[k]*mat[i][l] for r in mat for l in range(len(r)))
print('all residual 2-minors vanish. Full high rank 12 + indicator(W_x != 0), h*s a unit at 65521.')
