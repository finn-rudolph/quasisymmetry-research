from two_step import matrix
from itertools import combinations
import sympy as sp
from functools import reduce
for n in (5,6,7,8,9):
    mon, cols=matrix(n)
    m=sp.Matrix([[sp.sympify(str(row[j]).replace('^','**')) for j in (0,1,2,3,6)] for row in cols])
    nd=len(mon)
    examples=[]
    for ii in combinations(range(nd),5):
        if mon[ii[0]]!=(n-3,0,0): continue
        val=sp.factor(m[list(ii),:].det(method='domain-ge'))
        if val:
            examples.append((tuple(mon[k] for k in ii),str(val)))
            break
    sub = m.subs({sp.Symbol('a'):sp.Symbol('d'),sp.Symbol('b'):0})
    print(dict(n=n, nonround_minor=examples, round_rank=sub.rank()),flush=True)
