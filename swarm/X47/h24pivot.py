# Last updated 2026-11-27 07:59 by X47
"""First-normal unit pivots for r=P/h on the z=1/24 wall."""
import argparse
from functools import reduce
from flint import fmpq
from hcwall_thin import first_rows
from h32flat import projection_w, describe
from hregci import remove,p_unit

def run(path):
    R,P,U,V=first_rows(path,1)
    x,z,w,h,s,a=R.gens()
    L=P.derivative('w')
    u=projection_w(R,U,P-L*w,L)
    alpha=27*s*a+1
    for i,f in enumerate(u):
        g=f.subs({'z':fmpq(1,24)})
        print(i,'factors',describe(remove(g,[s])),flush=True)
        if g:
            v=g/alpha
            if remove(v,[s]).is_constant() and p_unit(remove(v,[s]).leading_coefficient()):
                print('pivot valid on the whole alpha!=0 wall',i,'generic projected shape',describe(f),flush=True)
    print('wall gcd of U row projections',describe(reduce(lambda a,b:a.gcd(b),[f.subs({'z':fmpq(1,24)}) for f in u])),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('first_normal');run(p.parse_args().first_normal)
