"""Exact supports and full scalar faces at a supercritical tie."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import sys
from collections import defaultdict
import sympy as sp
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"X78"))
from irregular_jets import NAMES,R,exact_rows
from critical_speed import ROWS

@lru_cache(None)
def polys():
    return dict(zip(ROWS,exact_rows(ROWS)[1]))

def group(poly):
    out=defaultdict(dict)
    for ex,co in poly.terms():
        i,a=map(int,ex[:2])
        j=sum(n*(ex[NAMES.index(f's{n}')]+ex[NAMES.index(f'y{n}')]) for n in range(1,11))
        out[i,a,int(j)][(0,)+tuple(ex[1:])]=co
    return {wt:R.from_dict(values) for wt,values in out.items()}

def tie():
    output={}
    for name,pol in polys().items():
        parts=group(pol)
        # The same faces win at every p>1 if the two linear inequalities hold.
        slope=max(a+j for i,a,j in parts)
        off=min(F(2*i+a,2) for i,a,j in parts if a+j==slope)
        face=sum((v for (i,a,j),v in parts.items() if a+j==slope and F(2*i+a,2)==off),R.constant(0))
        assert all(F(2*i+a,2)-(a+j)>=off-slope for i,a,j in parts),(name,off,slope)
        print(name,'weight',off,'-',slope,'p',face,flush=True)
        output[name]=face
    return output

if __name__=='__main__':
    tie()
    print('complete')
