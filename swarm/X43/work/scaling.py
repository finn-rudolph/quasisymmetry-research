# Last updated 2026-11-26 18:30 by X43
"""Check the wt-boundary row identities in Q[b,b^-1,t,y] before and after restriction to g=6."""
import sys
from collections import defaultdict
from pathlib import Path
from fractions import Fraction
from sympy import Matrix
from inputs import load_rows, digest, spec, toric_setup, toric_transform

src = Path(sys.argv[1]); p,rows = load_rows(src)
assert p == 0
line = []
for row in rows:
    f = defaultdict(int)
    for ((ih,ig),e),c in row.items():
        f[(ih,e)] += c*6**ig
    line.append({key:c for key,c in f.items() if c})
native=Path(sys.argv[2]); from qslib import msolve
pi=msolve.parse_input(native.read_text()); assert pi.report.ok
assert list(pi.variables)==['h0','a2v','a3v','s1v','nr2','nr3','zt']
from fractions import Fraction
for r,d in zip(line,pi.polys,strict=False):
    b={(e[0],e[1:6]):c for e,c in d.items()}
    key=next(iter(r)); u=Fraction(r[key],b[key]); assert u.numerator%65521 and u.denominator%65521
    assert r=={k:u*c for k,c in b.items()}
assert len(pi.polys)==len(line)+1
print('Native line rows agree up to scalar p-units',digest(native))
print('Source',digest(src),'rows',len(rows))
for unit in ['a3vwt','nr2wt','a2vwt','nr3wt','utT','vtT','rtT','Z2','Z3','ZN','X2','X3','XN']:
    V,bd,A = toric_setup(spec(unit))
    wtvar = bd[0]
    weights = list(Matrix(A).inv()*Matrix([1,1,0,1,0]))
    scale = [int(12*x) for x in weights]
    assert all(12*x == y for x,y in zip(weights,scale))
    # Shift each row using its full support. The two independently determined
    # systems of boundary shifts must agree, including on second blow-up charts.
    G,shifts = toric_transform(rows,V,bd,A,1,[wtvar],ret_mins=True)
    L,line_shifts = toric_transform(line,V,bd,A,1,[wtvar],ret_mins=True)
    assert shifts == line_shifts
    for plane,g6 in zip(G,L):
        lhs=defaultdict(int)
        for ((ih,ig),*ex),c in plane.items():
            degree=12*(ih+ig)+sum(d*n for d,n in zip(scale,ex))
            lhs[(degree,ih,*ex)] += c*6**ig
        lhs={key:c for key,c in lhs.items() if c}
        degrees={key[0] for key in lhs}
        assert len(degrees)==1
        d,=degrees
        assert lhs == {(d,*k):c for k,c in g6.items()}
    print(unit,'weights for b',list(zip(V,scale)), 'exact identities',len(G))
