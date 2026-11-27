# Last updated 2026-11-27 06:30 by X47
"""Normalize the sign symmetry on the order-four coefficient ideal, using s a unit."""
import argparse
from fractions import Fraction
from pathlib import Path
import pickle
from qslib import msolve, singular
from hcflat import integer_basis

def normalize(src):
    names,rows=pickle.loads(Path(src).read_bytes())
    assert list(names)==['x','z','s','a']
    out=[]
    for f in rows:
        exps=[s-x-a for x,z,s,a in f]
        m=min(exps)
        assert all((e-m)%2==0 for e in exps), (min(exps),max(exps),len(f))
        g={(int(x),int(z),int((s-x-a-m)//2),int(a)):tuple(map(int,c)) for (x,z,s,a),c in f.items()}
        assert len(g)==len(f)
        out.append(g)
    # Mathematically, x,z,s,a now stand for s*x,z,s^2,s*a respectively.
    return names,out

def run(a):
    names,rows=normalize(a.coefficients)
    Path(a.out).write_bytes(pickle.dumps((names,rows)))
    print('sign-invariant coefficient rows',[(len(f),max(m[2] for m in f)) for f in rows],flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('coefficients');p.add_argument('out');run(p.parse_args())
