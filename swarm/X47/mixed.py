# Last updated 2026-11-27 00:15 by X47
"""Newton fans of a parameter and tau in each projective jet chart."""
import argparse
import hashlib
import pickle
from fractions import Fraction
from pathlib import Path
from faces import chambers, test

def chart(rows, chosen):
    weights=(5,1,4)
    others=[i for i in range(3) if i!=chosen]
    result=[]
    for row in rows:
        degree=max(sum(m[j]*w for j,w in enumerate(weights)) for m in row)
        f={}
        for m,c in row.items():
            wd=sum(m[j]*w for j,w in enumerate(weights))
            key=tuple(m[j] for j in others)+(degree-wd,)+tuple(m[3:])
            assert key not in f
            f[key]=c
        result.append(f)
    return result

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('core');a=ap.parse_args()
    data=Path(a.core).read_bytes(); D=pickle.loads(data); rows=D['polys']; names=D['names']
    print('exact hash',hashlib.sha256(data).hexdigest(),flush=True)
    for i in range(3,6):
        for sign in (-1,):
            val,short=test(rows,names,i,(i-3+1)%3+3,sign,0,65521)
            print('finite axis',names[i],sign,val,short[:125],flush=True)
    for c in range(3):
        C=chart(rows,c); ns=[names[i] for i in range(3) if i!=c]+['tau']+list(names[3:])
        for j in range(3,6):
            for sign in (1,-1):
                values=[]
                for kind,a,b in chambers(C,2,j,1,sign):
                    dim,_=test(C,ns,2,j,a,b*sign,65521,first_parameter=2)
                    values.append((kind,str(Fraction(b*sign,a)),int(dim['dim']),int(dim['size'])))
                print('chart',names[c],ns[j],sign,values,flush=True)
