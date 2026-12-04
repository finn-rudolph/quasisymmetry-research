"""Inverse invariant shear at any elliptic Hessian, in (x=R-1,t=physical flux/scale).

The homogeneous weights of x,t are 1,2. Every division in the magnetic or
displacement recursion is by an integer or one power of the Hessian ratio.
"""
import argparse
from fractions import Fraction as Q
from pathlib import Path
import sys
from time import monotonic

from round_shear import HERE
from higher import setup
from universal import Laurent,ell_power

class Jet(dict):
    degree=0
    cast=staticmethod(Q)

    def __add__(self,other):
        if not isinstance(other,Jet):other=term(other)
        out=Jet(self)
        for k,c in other.items():
            v=out.get(k,0)+c
            if v:out[k]=v
            else:out.pop(k,None)
        return out
    __radd__=__add__
    def __neg__(self):return Jet((k,-v) for k,v in self.items())
    def __sub__(self,other):return self+(-other)
    def __rsub__(self,other):return other+(-self)
    def __mul__(self,other):
        if not isinstance(other,Jet):
            return Jet((k,v*other) for k,v in self.items()) if other else Jet()
        out={}
        for (i,j),v in self.items():
            for (a,b),z in other.items():
                k=i+a,j+b
                if k[0]+2*k[1]<=self.degree:out[k]=out.get(k,0)+v*z
        return Jet((k,z) for k,z in out.items() if z)
    __rmul__=__mul__
    def part(self,n):return Jet((k,v) for k,v in self.items() if k[0]+2*k[1]==n)
    def dx(self):return Jet(((i-1,j),v*i) for (i,j),v in self.items() if i)
    def dt(self):return Jet(((i,j-1),v*j) for (i,j),v in self.items() if j)
    def it(self):return Jet(((i,j+1),v/(j+1)) for (i,j),v in self.items())

def term(v,i=0,j=0):
    return Jet({(i,j):Jet.cast(v)}) if v else Jet()

NAMES=['b1','v0','b2','s1','v1','c','ell','g']

def context(p,ell,fixed=None):
    fixed=dict(fixed or {})
    if ell is not None:fixed['ell']=ell
    names=[k for k in NAMES if k not in fixed]
    raw,gens=setup(names,p)
    if ell is None:
        assert names[-2:]==['ell','g']
        Laurent.cast_poly=staticmethod(raw)
        Laurent.gen=gens[-2]
        ell_power.cache_clear()
        cast=Laurent.cast
    else:cast=raw
    var=dict(zip(names,map(cast,gens)))
    var.update((k,cast(v)) for k,v in fixed.items())
    return names,var,cast

def generate(nmax,t,cast,report=True,verify=True):
    Jet.cast=staticmethod(cast)
    Jet.degree=nmax
    ell,g=t['ell'],t['g']
    x=term(1,1)
    R=1+x
    ri=Jet({(i,0):cast((-1)**i) for i in range(nmax+1)})
    r2m=2*x+x*x
    q=term(ell,1)
    D=term(2,0,1)-term(ell,2)
    b,v,a=term(1),Jet(),Jet()
    C,V=term(-ell-1),Jet()
    zero=cast(0)
    rows=[]
    for n in range(1,nmax-1):
        started=monotonic()
        Jet.degree=n+2
        # Axis-regular expressions for A/w_z, h_t and the physical derivative b.
        J=2*(C-V).it()
        S=q*q+D
        T=J+S-R*(q*q.dx()+D.dx()*cast(Q(1,2)))
        a+=(-(R*(q*b+D*v)+T*a)*g).part(n)
        v+=(-a.dx()-ri*a).part(n-1)
        b+=(v.dx()+q.dt()*v+q*v.dt()).part(n-2).it()
        h=t['b1'] if n==1 else t['b2'] if n==2 else zero
        b+=term(h,n)
        q+=((ri*b-b.dx()-q*b.dt()-D*v.dt()-D.dt()*v*cast(Q(3,2))-2*b*q.dt())
             .part(n-1).it()*cast(Q(1,2)))
        fresh={1:t['v0'],2:t['s1'],3:t['v1'],4:g*t['c']}.get(n,zero)
        k=n//2
        if n%2:V+=term(fresh,0,k)
        else:C+=term(fresh,0,k)
        D+=((ri*q-C-r2m*V-q.dx()-q*q.dt())*2).part(n).it()
        def defect():return (D.dx()-2*D*q.dt()+q*D.dt()).part(n+1)
        e=defect()
        def slot(j):return e.get((n+1-2*j,j),zero)
        # Only the final one or two slots see a new profile. Only the
        # first three slots see the remaining three integration constants.
        if n>=5:
            if n%2:
                fresh=slot(k+1)*cast(Q(k+1,4))
                D+=term(fresh*cast(Q(-4,k+1)),1,k+1)
                V+=term(fresh,0,k)
            else:
                fresh=slot(k)/(2*ell)
                D+=term(fresh*cast(Q(-2,k+1)),0,k+1)
                C+=term(fresh,0,k)
            e=defect()
        if n>=3:
            h=-slot(2)*cast(Q(2,n*(n-1)*(n-2)))
            b+=term(h,n)
            q+=term(-h*cast(Q(n,2)),n-1,1)
            D+=term(ell*h*n,n,1)+term(h*cast(Q(n*(n-1),2)),n-2,2)
            e=defect()
        p=slot(1)*cast(Q(1,2*n*(n+1)))
        q+=term(p,n+1)
        D+=term(-2*(n+1)*p,n,1)
        e=defect()
        radial=-slot(0)/(n+2)
        D+=term(radial,n+2)
        e=defect()
        assert all(3<=j<(n+1)//2 for _,j in e),(n,e.keys())
        if verify:
            assert not (a*(1+T*g)+R*(q*b+D*v)*g).part(n)
            assert not (a.dx()+ri*a+v).part(n-1)
            assert not (v.dx()+q.dt()*v+q*v.dt()-b.dt()).part(n-2)
            assert not (b.dx()-ri*b+q*b.dt()+D*v.dt()+D.dt()*v*cast(Q(3,2))+2*b*q.dt()).part(n-1)
            assert not (D.dt()+2*(q.dx()+q*q.dt()-ri*q+C+r2m*V)).part(n)
        sizes=[]
        for (_,j),z in sorted(e.items(),key=lambda kv:kv[0][1]):
            if hasattr(z,'f'):
                f=z.f//g.f
                assert f*g.f==z.f
                shift=z.shift
            else:
                f=z//g
                assert f*g==z
                shift=0
            rows.append((n+2,j,f,shift))
            sizes.append((j,len(f),int(f.total_degree()),shift))
        if report and sizes:
            print('flux degree',n+2,'residuals',sizes,'seconds',round(monotonic()-started,2),flush=True)
    return rows,(q,D,b,v,a,C,V)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('n',type=int)
    ap.add_argument('--prime',type=int,default=40009)
    ap.add_argument('--ell',default='1',help='rational Hessian ratio or sym')
    ap.add_argument('--fixed',default='')
    ap.add_argument('--no-verify',action='store_true')
    ap.add_argument('--input')
    args=ap.parse_args()
    fixed={k:Q(v) for k,v in (s.split('=') for s in args.fixed.split(',') if s)}
    ell=None if args.ell=='sym' else Q(args.ell)
    names,t,cast=context(args.prime,ell,fixed)
    rows,_=generate(args.n,t,cast,verify=not args.no_verify)
    if args.input:
        from qslib.msolve import write_input
        guard=t['v0']*t['g']*t['ell']
        if hasattr(guard,'f'):
            guard=guard.f*t['ell'].gen**guard.shift
        write_input(Path(args.input),[r for _,_,r,_ in rows],args.prime,variables=names,guards=[guard],guard_weight=4)
    print('PASS rows',len(rows),flush=True)

if __name__=='__main__':main()
