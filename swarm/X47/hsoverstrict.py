# Last updated 2026-11-27 02:13 by X47
"""Finite b/h chart when v(s)<v(h) and s goes to zero."""
import argparse
from flint import fmpq
from edgeforms import build
from hscorner import corner, clean

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('core')
    p.add_argument('--rows',type=int,default=17)
    p.add_argument('--terms',type=int,default=26000)
    a=p.parse_args()
    _,R,original=build(a.core)
    x,A,w,H,s,Z=R.gens()
    for root in ('0','1/8'):
        c=fmpq(root)
        repl=(x,c+s*Z,w,s*H,s,H*A+(2-32*c)*Z-16*s*Z**2)
        rows=[clean(R,f.compose(*repl)) for f in sorted(original,key=len)[:a.rows]]
        print('root',root,'finite strict row sizes',list(map(len,rows)),flush=True)
        corner(R,rows,a.terms,controls=False)
