"""Collect raw combinations whose most singular order cancels before valuation."""
from maximal_field import Maximal, layers, strip, K
from flint import fmpq as Q
import sympy as sp


def collect(m):
    rows=dict(layers())
    out={}
    for key,other,b in [('H33','H31',3),('H43','H41',3),('H44','H42',2)]:
        for i in sorted(rows[key].keys() | rows[other].keys()):
            f=b*rows[key].get(i,0)+rows[other].get(i,0)
            if f:
                name=key+'sum'
                print(name,'input',i,len(f),str(f) if len(f)<35 else '',flush=True)
                m.raw[name]=f
                out[name]=strip(m.row(name))
                break
    return out

if __name__=='__main__':
    m=Maximal()
    for key,f in collect(m).items():
        print(key,'reduced length',len(f),'factor', f.factor() if len(f)<100 else 'long',flush=True)
    print('complete')
