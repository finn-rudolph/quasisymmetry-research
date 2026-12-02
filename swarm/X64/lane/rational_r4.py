"""Exact enumeration of the base-field rational points only. No field equations are differentiated."""
import argparse
import time
import numpy as np
from r4_mod import Model, QUOT

# Store arrays in (c,d,a,u,v,j) order, in one t slice at a time.
ORDER=(2,3,1,4,5,6)


class GridPolynomial:
    def __init__(self,f,p):
        self.p=p
        pairs=list(f.terms())
        mon=np.asarray([e for e,v in pairs],dtype=np.int32)
        coeff=np.asarray([int(v) for e,v in pairs],dtype=np.int64)
        self.t=mon[:,0]%(p-1)
        coords=[]
        for i in ORDER:
            e=mon[:,i]
            # Polynomial functions on the torus and on the whole affine line have different reductions.
            coords.append(e%(p-1) if i in (2,3) else np.where(e==0,0,1+(e-1)%(p-1)))
        self.shape=tuple(int(e.max())+1 for e in coords)
        self.where=np.ravel_multi_index(coords,self.shape)
        self.coeff=coeff
        self.powers=[]
        for j,length in enumerate(self.shape[:-1]):
            points=range(1,p) if j<2 else range(p)
            self.powers.append(np.array([[pow(x,e,p) for e in range(length)] for x in points],dtype=np.int32))
        self.tpow=np.array([[pow(x,e,p) for e in range(p)] for x in range(p)],dtype=np.int64)

    def at(self,t):
        # Everything through the final Horner evaluation is integer arithmetic.
        box=np.zeros(np.prod(self.shape),dtype=np.int64)
        np.add.at(box,self.where,self.coeff*self.tpow[t,self.t])
        box=(box%self.p).astype(np.int32).reshape(self.shape)
        for j,powers in enumerate(self.powers):
            old=np.moveaxis(box,j,-1)
            new=old@powers.T
            box=np.moveaxis(new%self.p,-1,j)
        return box


def horner(a,x,p):
    v=a[...,-1]
    for j in range(a.shape[-1]-2,-1,-1):
        v=(v*x+a[...,j])%p
    return v


def enumerate_points(m,orders=8):
    p=m.p
    assert p<100 # all tensor dot products fit in signed int32
    f,den=m.num0,m.den0
    nums=[]
    for _ in range(orders):
        f,den=m.prolong(f,den)
        nums.append(f)
    grid=[GridPolynomial(f,p) for f in nums[:4]]
    counts=[(p-1)**3*p**4]+[0]*orders
    survivors=[]
    for t in range(1,p):
        coeff=grid[0].at(t)
        blocks=[]
        for j in range(p):
            coords=np.nonzero(horner(coeff,j,p)==0)
            block=np.column_stack((*coords,np.full(len(coords[0]),j,dtype=np.int32)))
            blocks.append(block.astype(np.int32))
        candidates=np.concatenate(blocks)
        counts[1]+=len(candidates)
        for k,g in enumerate(grid[1:],2):
            coeff=g.at(t)
            x=coeff[tuple(candidates[:,:-1].T)]
            candidates=candidates[horner(x,candidates[:,-1],p)==0]
            counts[k]+=len(candidates)
        # Remaining population is small. c,d grid indices start at field element 1.
        pts=[(t,int(a),int(c)+1,int(d)+1,int(u),int(v),int(j)) for c,d,a,u,v,j in candidates]
        for k,f in enumerate(nums[4:],5):
            pts=[pt for pt in pts if not f(*pt)]
            counts[k]+=len(pts)
        survivors+=pts
    # Compare to the equilibrium classification directly, independent of the sieve.
    expected=[]
    for t in range(1,p):
        for a in range(p):
            b=(a+m.delta*t)%p
            den=pow(2*m.delta*t,-1,p)
            c=(m.params['hF']-a*a)*den%p
            d=(b*b-m.params['hF'])*den%p
            rate=(a-2*c)%p
            pt=(t,a,c,d,2*rate%p,-2*rate%p,0)
            if c and d and all(not f(*pt) for f in m.field):
                expected.append(pt)
    assert set(expected)<=set(survivors)
    return counts,expected,sorted(set(survivors)-set(expected))


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--prime',type=int,default=13)
    ap.add_argument('--seed',type=int,default=64)
    ap.add_argument('--killing',action='store_true')
    ap.add_argument('--k',type=int,default=8)
    ap.add_argument('--delta',default='sample',help='sample, all, or comma-separated nonzero values')
    args=ap.parse_args()
    assert args.k>=4
    p=args.prime
    base=Model(p,args.seed,args.killing)
    print('p,i,params',p,base.i,base.params,flush=True)
    ds=(range(1,p) if args.delta=='all' else
        ([base.delta] if args.delta=='sample' else [int(x) for x in args.delta.split(',')]))
    total=[0]*(args.k+1)
    ktotal=0
    for d in ds:
        m=Model(p,args.seed,args.killing,delta=d)
        start=time.monotonic()
        counts,equilibria,more=enumerate_points(m,args.k)
        if args.seed==64 and p in (13,17) and not args.killing and args.k>=8:
            assert not more and counts[8]==len(equilibria)
        total=[a+b for a,b in zip(total,counts)]
        ktotal+=len(equilibria)
        print('delta',d,'counts',counts,'equilibria',equilibria,'other',more[:8],'#other',len(more),
              'wall',round(time.monotonic()-start,2),flush=True)
    print('total',total,'equilibrium count',ktotal,flush=True)


if __name__=='__main__':
    main()
