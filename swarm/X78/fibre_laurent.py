"""Unfix any subset of (t,c,d), retaining their Laurent powers throughout."""
import argparse
from functools import lru_cache
from hashlib import sha256
from time import monotonic
from flint import nmod_mpoly_ctx
from sympy import sqrt_mod

from fibre_ideal import HERE, LOWER, NAMES, POSITIONS, fibre, orbit_ring, recovery, sample, prefix
from qslib import msolve
from slice_psi import psi


class LaurentRing:
    def __init__(self,p,free):
        self.p=p
        self.free=tuple(free)
        self.A=nmod_mpoly_ctx.get((*NAMES,*free),modulus=p)
        self.zeros=(0,)*len(free)
        self.ngens=len(NAMES)
        self.degree0=(0,)*(len(NAMES)+len(free))

    @lru_cache(maxsize=1024)
    def mon(self,offset):
        return self.A.from_dict({(0,)*self.ngens+offset:1})

    @lru_cache(maxsize=512)
    def constant(self,x):
        return Laurent(self,self.A.constant(x),self.zeros)

    @lru_cache(None)
    def gens(self):
        out=[Laurent(self,x,self.zeros) for x in self.A.gens()[:self.ngens]]
        for j in range(len(self.free)):
            out.append(Laurent(self,self.A.constant(1),tuple(int(k==j) for k in range(len(self.free)))))
        return tuple(out)

    def gen(self,j): return self.gens()[j]


class Laurent:
    """A FLINT polynomial multiplied by an invertible position monomial."""
    __slots__=('R','f','shift')

    def __init__(self,R,f,shift): self.R,self.f,self.shift=R,f,shift
    def context(self): return self.R
    def __bool__(self): return bool(self.f)
    def __repr__(self): return f'{self.shift}*({self.f})'
    def __neg__(self): return Laurent(self.R,-self.f,self.shift)
    def __sub__(self,o): return self+(-o)
    def __rsub__(self,o): return o+(-self)

    def __add__(self,o):
        if not isinstance(o,Laurent): o=self.R.constant(o)
        if not self.f: return o
        if not o.f: return self
        if self.shift==o.shift: return Laurent(self.R,self.f+o.f,self.shift)
        sh=tuple(map(min,self.shift,o.shift))
        g=self.f*self.R.mon(tuple(k-j for k,j in zip(self.shift,sh))) if sh!=self.shift else self.f
        h=o.f*self.R.mon(tuple(k-j for k,j in zip(o.shift,sh))) if sh!=o.shift else o.f
        return Laurent(self.R,g+h,sh)

    __radd__=__add__

    def __mul__(self,o):
        if not isinstance(o,Laurent): return Laurent(self.R,self.f*o,self.shift)
        return Laurent(self.R,self.f*o.f,tuple(k+j for k,j in zip(self.shift,o.shift)))

    __rmul__=__mul__

    def __eq__(self,o): return not (self-o)

    def __mod__(self,n):
        assert n==self.R.p
        return self

    def __pow__(self,n,mod=None):
        assert mod is None or mod==self.R.p
        if n<0: return self.unit_inverse()**(-n)
        return Laurent(self.R,self.f**n,tuple(n*j for j in self.shift))

    def normalized(self):
        """Move all common position powers out of the polynomial numerator."""
        if not self.f: return self.R.constant(0)
        shift=self.f.term_content().monomial(0)[self.R.ngens:]
        if not any(shift): return self
        return Laurent(self.R,self.f//self.R.mon(shift),tuple(k+j for k,j in zip(self.shift,shift)))

    def unit_inverse(self):
        z=self.normalized()
        assert z.f and z.f.is_constant()
        return Laurent(self.R,self.R.A.constant(pow(int(z.f.leading_coefficient()),-1,self.R.p)),
                       tuple(-k for k in z.shift))

    def gcd(self,o):
        af=self.normalized().f
        bf=o.normalized().f
        return Laurent(self.R,af.gcd(bf),self.R.zeros)

    def __floordiv__(self,o):
        a,b=self.normalized(),o.normalized()
        q,r=divmod(a.f,b.f)
        assert not r
        return Laurent(self.R,q,tuple(k-j for k,j in zip(a.shift,b.shift)))

    def at(self,values):
        f=self.f.subs(dict(zip(self.R.free,values)))
        for a,k in zip(values,self.shift): f*=pow(a,k,self.R.p)
        return f


def build(p,free,include_psi,lower=LOWER,positions=POSITIONS,check=True,weight=1,write=True,seed=None):
    then=monotonic()
    R=LaurentRing(p,free)
    allpos='tcd'
    freevals=list(positions[allpos.index(name)] for name in free)
    pos=tuple(R.gen(len(NAMES)+free.index(k)) if k in free else R.constant(value) for k,value in zip(allpos,positions))
    a=R.gen(0); t,c,d=pos
    i=int(sqrt_mod(-1,p))
    print('p',p,'seed',seed,'lower',lower,'free',free,'chart test point',positions,flush=True)
    _,ts,i=orbit_ring(R,p,i,pos,lower,2,8 if include_psi else 6,Laurent.unit_inverse)
    print('orbit seconds',round(monotonic()-then,2),flush=True)
    data=recovery(R,ts,i,pos,lower)
    ga=lower[0]-a*a-2*t*c
    gb=lower[0]-(a+t)**2+2*t*d
    guard=ga*gb
    (data['det']//guard).unit_inverse()
    (data['h4'][1]//data['det']).unit_inverse()
    pols=list(data['rawG'])
    labels=['DXi','W12','W21','H22']
    if include_psi:
        num,den=psi(data,pos,lower)
        for h in (ga,gb):
            while True:
                gg=den.gcd(h)
                if gg.f.is_constant(): break
                den=den//gg
        den.unit_inverse()
        pols.append(num)
        labels.append('Psi')
    print('recovery seconds',round(monotonic()-then,2),flush=True)
    def clean(f):
        z=f.normalized()
        for h in (ga,gb):
            while True:
                gg=z.gcd(h)
                if gg.f.is_constant(): break
                z=z//gg
        val=z.normalized().f
        return val*pow(int(val.leading_coefficient()),-1,p)
    G=[clean(f) for f in pols]
    if check:
        ref=fibre(p,positions,lower)
        targets=list(ref['G'])
        if include_psi: targets.append(psi(ref,positions,lower)[0])
        AA=nmod_mpoly_ctx.get(NAMES,modulus=p)
        for label,v,y in zip(labels,G,targets):
            s=v.subs(dict(zip(free,freevals)))
            z=AA.from_dict({e[:4]:int(c) for e,c in s.terms()})
            assert z and y
            # The only removable factors in either generating set are charter guards.
            fac=z.gcd(y)
            for q in (z//fac,y//fac):
                while not q.is_constant():
                    g=q.gcd(ref['guard'])
                    assert not g.is_constant(),label
                    q=q//g
        print('all rows specialize correctly up to guard units',flush=True)
    for label,v in zip(labels,G):
        print(label,'terms',len(v),'total degree',v.total_degree(),'degrees',v.degrees(),flush=True)
    if write:
        stem=prefix(p,seed)+f'_{"".join(free) or "fixed"}_{"GP" if include_psi else "G"}_w{weight}'
        dest=HERE/'scratch'/(stem+'.in')
        aux=guard.normalized().f*R.mon((1,)*len(free))
        msolve.write_input(dest,G,p,variables=R.A.names(),guards=[aux],guard_weight=weight)
        print('input',dest.name,'bytes',dest.stat().st_size,'sha256',sha256(dest.read_bytes()).hexdigest(),flush=True)
    print('seconds',round(monotonic()-then,2),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--prime',type=int,default=65521)
    ap.add_argument('--seed',type=int)
    ap.add_argument('--free',default='tcd')
    ap.add_argument('--psi',action='store_true')
    ap.add_argument('--weight',type=int,default=4)
    ap.add_argument('--skip-control',action='store_true')
    args=ap.parse_args()
    assert sorted(set(args.free))==sorted(args.free) and set(args.free)<=set('tcd')
    lower,pos=sample(args.seed)
    build(args.prime,list(args.free),args.psi,lower,pos,check=not args.skip_control,weight=args.weight,seed=args.seed)
