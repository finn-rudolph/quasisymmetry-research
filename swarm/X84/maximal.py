"""Maximal centre, initial fixed-profile Frenet rows in the generic DVR."""
from collections import defaultdict
from pathlib import Path
import sys
from flint import fmpq, fmpq_mpoly_ctx
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"X78"))
from irregular_jets import exact_rows, NAMES, R
from critical_speed import ROWS

def layers():
    field, rr=exact_rows(ROWS)
    g=dict(zip(NAMES,R.gens()))
    subs={"omF":4,"lFG":-2*g["omG"]}
    for name,pol in zip(ROWS,rr):
        for k,v in subs.items():
            if isinstance(v,int): pol=pol.subs({k:v})
            else:
                j=NAMES.index(k)
                a=list(R.gens());a[j]=v
                pol=pol.compose(*a)
        out=defaultdict(dict)
        for ex,co in pol.terms():
            degree=ex[0]-ex[1]-sum(j*(ex[NAMES.index(f's{j}')]+ex[NAMES.index(f'y{j}')]) for j in range(1,11))
            key=(0,)+tuple(ex[1:])
            out[degree][key]=co
        yield name,{w:R.from_dict(dct) for w,dct in sorted(out.items())}

def main():
    for name,ls in layers():
        tail=list(ls.items())[:2]
        for w,p in tail:
            print(name,w,len(p),str(p) if len(p)<100 else 'long',flush=True)
if __name__=='__main__':main()
