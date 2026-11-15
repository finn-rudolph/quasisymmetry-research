"""X21: fresh Cartesian jet assembly, not an import of any stage equations.

Only seed coefficient generation is reused. Ordinary Taylor coefficients,
our own monomial ordering, harmonic recursion, and forward differentiation.
MHS uses polynomial-cleared rows F E1 and F Q (triangular row units at F0!=0).
Run only with swarm/sw run X25. All output is within this directory.
"""
import argparse
from fractions import Fraction
from functools import lru_cache
import hashlib
import importlib.util
import json
from math import comb
from pathlib import Path
import sys
import time

import numpy as np
from scipy.sparse import csr_matrix
from flint import nmod_mat

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'swarm/X25/runs'


def module(name, filename):
    spec = importlib.util.spec_from_file_location(name, ROOT / filename)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


def qm(q, p):
    q = Fraction(q)
    return q.numerator * pow(q.denominator, -1, p) % p


class Algebra:
    def __init__(self, L, p):
        self.L, self.p = L, p
        # Deliberately different ordering from earlier lanes: z first in
        # each degree, then y. All row/column meanings are saved by code.
        self.mons = [(a,b,d-a-b) for d in range(L+1)
                     for a in range(d+1) for b in range(d-a+1)]
        self.idx = {m:i for i,m in enumerate(self.mons)}
        self.n = len(self.mons)
        self.degree = np.array([sum(m) for m in self.mons])
        self.derivatives = []
        for k in range(3):
            src, dst, fac = [], [], []
            for i,m in enumerate(self.mons):
                if m[k]:
                    mm=list(m);mm[k]-=1
                    src.append(i);dst.append(self.idx[tuple(mm)]);fac.append(m[k])
            self.derivatives.append((np.array(src), np.array(dst), np.array(fac)))
        ai, bi, ci = [], [], []
        for i,a in enumerate(self.mons):
            for j,b in enumerate(self.mons):
                if sum(a)+sum(b)>L: break
                ai.append(i);bi.append(j)
                ci.append(self.idx[tuple(a[k]+b[k] for k in range(3))])
        self.ai, self.bi, self.ci = map(np.array, (ai,bi,ci))

    def zero(self): return np.zeros(self.n,dtype=np.int64)

    def constant(self,c):
        x=self.zero();x[0]=int(c)%self.p;return x

    def poly(self,d):
        a=self.zero()
        for m,q in d.items():
            if m in self.idx:a[self.idx[m]]=qm(q,self.p)
        return a

    def deriv(self,a,k):
        out=np.zeros_like(a);src,dst,fac=self.derivatives[k]
        if a.ndim==1:out[dst]=a[src]*fac
        else:out[dst]=a[src]*fac[:,None]
        return out%self.p

    def operator(self,a):
        nz=a[self.ai]!=0
        return csr_matrix((a[self.ai[nz]],(self.ci[nz],self.bi[nz])),shape=(self.n,self.n))

    def mul(self,a,b):return (self.operator(a)@b)%self.p


class Jet:
    """First-order dual number whose value is a truncated spatial series."""
    def __init__(self,R,v,d):self.R,self.v,self.d=R,v,d
    def __add__(self,b):
        if not isinstance(b,Jet):b=self.const(b)
        return Jet(self.R,(self.v+b.v)%self.R.p,(self.d+b.d)%self.R.p)
    __radd__=__add__
    def __neg__(self):return Jet(self.R,(-self.v)%self.R.p,(-self.d)%self.R.p)
    def __sub__(self,b):return self+-b
    def __rsub__(self,b):return -self+b
    def __mul__(self,b):
        if not isinstance(b,Jet):
            return Jet(self.R,(self.v*int(b))%self.R.p,(self.d*int(b))%self.R.p)
        ma=self.R.operator(self.v);mb=self.R.operator(b.v)
        return Jet(self.R,(ma@b.v)%self.R.p,(ma@b.d+mb@self.d)%self.R.p)
    __rmul__=__mul__
    def const(self,c):return Jet(self.R,self.R.constant(c),np.zeros_like(self.d))
    def der(self,k):return Jet(self.R,self.R.deriv(self.v,k),self.R.deriv(self.d,k))


class Vacuum:
    def __init__(self,L,p):
        self.L,self.p=L,p;self.R=Algebra(L,p);R=self.R
        free=[m for m in R.mons if m[2]<2 and sum(m)>0]
        self.columns=[('chi',0,m) for m in free]+[
            ('u',k,m) for k in range(3) for m in R.mons if sum(m)<L]
        self.n=len(self.columns);self.index={c:i for i,c in enumerate(self.columns)}
        # Solving Delta chi=0 by analytic Cauchy data on z=0. This is
        # independent recursion, not the imported Stage harmonic matrix.
        @lru_cache(None)
        def basis(m):
            a,b,c=m
            if c<2:return {self.index['chi',0,m]:1} if sum(m) else {}
            out={};den=pow(c*(c-1),-1,p)
            for mm,f in [((a+2,b,c-2),(a+2)*(a+1)),((a,b+2,c-2),(b+2)*(b+1))]:
                for j,t in basis(mm).items():out[j]=(out.get(j,0)-f*t*den)%p
            return out
        self.maps=[np.zeros((R.n,self.n),dtype=np.int64) for _ in range(4)]
        for i,m in enumerate(R.mons):
            for j,t in basis(m).items():self.maps[0][i,j]=t
        for j,(name,k,m) in enumerate(self.columns):
            if name=='u':self.maps[k+1][R.idx[m],j]=1

    def pack(self,chi,u):
        return np.array([qm(chi.get(m,0) if name=='chi' else u[k].get(m,0),self.p)
                         for name,k,m in self.columns],dtype=np.int64)

    def evaluate(self,x):
        R=self.R
        chi,*u=[Jet(R,(M@x)%self.p,M) for M in self.maps]
        B=[chi.der(k) for k in range(3)]
        div=sum(u[k].der(k) for k in range(3))
        bracket=[sum(u[k]*B[j].der(k)-B[k]*u[j].der(k) for k in range(3)) for j in range(3)]
        dot=sum(u[k]*B[k] for k in range(3))-1
        rows=[(div,self.L-2)]+[(b,self.L-2) for b in bracket]+[(dot,self.L-1)]
        return self.collect(rows)

    def collect(self,rows):
        return (np.concatenate([a.v[self.R.degree<=d] for a,d in rows]),
                np.concatenate([a.d[self.R.degree<=d] for a,d in rows]))

    def strain(self,order=0):
        sel=self.R.degree<=order
        return np.concatenate([(self.R.deriv(self.maps[i+1],j)[sel]+
                                self.R.deriv(self.maps[j+1],i)[sel])%self.p
                               for i in range(3) for j in range(i,3)])


class MHS:
    def __init__(self,L,p):
        self.L,self.p=L,p;self.R=Algebra(L,p);R=self.R
        self.columns=[('p',0,m) for m in R.mons if sum(m)>0]+[
            ('B',k,m) for k in range(3) for m in R.mons if sum(m)<L]+[
            ('c',0,k) for k in range(L)]+[('d',0,k) for k in range(L-1)]
        self.n=len(self.columns);self.index={c:i for i,c in enumerate(self.columns)}

    def pack_seed(self,S,x):
        old={}
        for j,(name,lev,k,m) in enumerate(S.cols):
            old[name,k,S.R.mons[m] if name in ('p','B') else m]=int(x[j])
        return np.array([old[c] for c in self.columns],dtype=np.int64)

    def evaluate(self,x,strain=False):
        R=self.R;p=self.p
        def field(name,k):
            v=R.zero();d=np.zeros((R.n,self.n),dtype=np.int64)
            for j,(nn,kk,m) in enumerate(self.columns):
                if nn==name and kk==k:v[R.idx[m]]=x[j];d[R.idx[m],j]=1
            return Jet(R,v,d)
        pp=field('p',0);B=[field('B',k) for k in range(3)]
        def parameter(name,k):
            j=self.index[name,0,k];d=np.zeros((R.n,self.n),dtype=np.int64);d[0,j]=1
            return Jet(R,R.constant(x[j]),d)
        # Horner evaluation gives every derivative in p and in the free
        # profile coefficients without using an externally coded formula.
        def profile(name,n):
            acc=parameter(name,n-1)
            for k in reversed(range(n-1)):acc=acc*pp+parameter(name,k)
            return acc
        C=profile('c',self.L);D=profile('d',self.L-1)
        gp=[pp.der(k) for k in range(3)]
        F=sum(b*b for b in B)
        H=[C*B[k]+gp[(k+1)%3]*B[(k+2)%3]-gp[(k+2)%3]*B[(k+1)%3] for k in range(3)]
        curl=[B[(k+2)%3].der((k+1)%3)-B[(k+1)%3].der((k+2)%3) for k in range(3)]
        force=[F*(curl[k]+D*B[k])+H[k] for k in range(3)]
        div=sum(B[k].der(k) for k in range(3))
        tangent=sum(B[k]*gp[k] for k in range(3))
        qs=sum(H[k]*F.der(k) for k in range(3))
        rows=[(a,self.L-2) for a in force]+[(div,self.L-2),(qs,self.L-2),(tangent,self.L-1)]
        result=(np.concatenate([a.v[R.degree<=d] for a,d in rows]),
                np.concatenate([a.d[R.degree<=d] for a,d in rows]))
        if not strain:return result
        Cp=(self.L-1)*parameter('c',self.L-1)
        for k in reversed(range(1,self.L-1)):Cp=Cp*pp+k*parameter('c',k)
        tensor=[]
        for i in range(3):
            for j in range(i,3):
                tensor.append(C*F*(H[i].der(j)+H[j].der(i))
                              -C*(H[i]*F.der(j)+H[j]*F.der(i))
                              -F*(Cp-D)*(H[i]*gp[j]+H[j]*gp[i]))
        assert all(a.v[0]==0 for a in tensor),'symmetric seed normalized strain'
        return *result,np.array([a.d[0] for a in tensor])


def ns(A,p):
    rr,r=nmod_mat(A.tolist(),p).rref()
    piv=[next(j for j in range(A.shape[1]) if rr[i,j]) for i in range(r)]
    free=[j for j in range(A.shape[1]) if j not in piv]
    V=np.zeros((A.shape[1],len(free)),dtype=np.int64)
    for k,j in enumerate(free):
        V[j,k]=1
        for i,jp in enumerate(piv):V[jp,k]=-int(rr[i,j])%p
    assert not np.any((A@V)%p)
    return V


def certificate(A,p):
    rr,r=nmod_mat(A.tolist(),p).rref()
    cols=[next(j for j in range(A.shape[1]) if rr[i,j]) for i in range(r)]
    rt,rank=nmod_mat(A[:,cols].T.tolist(),p).rref();assert rank==r
    rows=[next(j for j in range(A.shape[0]) if rt[i,j]) for i in range(r)]
    det=int(nmod_mat(A[np.ix_(rows,cols)].tolist(),p).det());assert det
    return dict(rank=r,rows=rows,columns=cols,det_mod_p=det,
                sha256=hashlib.sha256(A.astype('<i8').tobytes()).hexdigest())


def vacuum_seed(S,name):
    sys.path.insert(0,str(ROOT/'swarm/M16'))
    if name in ('simple','generic','translation'):
        seeds=module('x21_vac_seed','swarm/M16/seeds.py')
        if name=='simple':old,x=seeds.axisym(S.L,1,[0,1],1,1,p=S.p)
        if name=='generic':old,x=seeds.axisym(S.L,1,['1/3','1/2','-1/5','1/7'],'3/2','1/5',p=S.p)
        if name=='translation':old,x=seeds.transl(S.L,1,seeds.x+2*seeds.y+(seeds.x**2-seeds.y**2)/2,p=S.p)
        chi,u=old.fields(x)
        pol=lambda a:{m:int(a[i]) for i,m in enumerate(old.R.mons) if a[i]}
        return S.pack(pol(chi),[pol(a) for a in u]),None,{}
    sys.path.insert(0,str(ROOT/'swarm/X17'))
    if name=='gaussian':
        g=module('x21_gaussian','swarm/X17/gaussian.py')
        chi,u,f,v=g.seed_polys(S.L)
        return S.pack(chi,u),S.pack(f,v),{}
    if name=='resonance':
        rr=module('x21_resonance','swarm/X19/profiles_resonance_ranks.py')
        pairs=rr.algebraic_data(S.L)
        roots=[k for k in range(1,S.p) if 11*k*k%S.p==1]
        assert roots,'Choose a prime splitting Q(sqrt(11))'
        k=roots[0]
        xx=[(S.pack(*pair[0])+k*S.pack(*pair[1]))%S.p for pair in pairs]
        return *xx,dict(k_mod_p=k,relation='11 k^2 = 1')
    raise ValueError(name)


def run_vacuum(L,p,name,mixed):
    ts=time.time();S=Vacuum(L,p);x,e,extra=vacuum_seed(S,name)
    r,J=S.evaluate(x);assert not np.any(r),'nonzero independent seed residual'
    out=dict(system='vacuum',L=L,prime=p,seed=name,unknowns=S.n,rows=len(r),seed_residual_zero=True,**extra)
    out['J']=certificate(J,p)
    if e is not None:
        assert not np.any((J@e)%p),'nonzero mode residual'
        _,Je=S.evaluate(e);_,J0=S.evaluate(np.zeros_like(x));H=(Je-J0)%p
        quad=(H@e)%p*pow(2,-1,p)%p
        out['J_pure']=certificate(np.column_stack((J,quad)),p)
        out['mode_verified']=True
        if mixed:
            T=ns(np.vstack((J,S.strain())),p)
            out['TN_dimension']=T.shape[1]
            mix=(H@T)%p
            out['J_mixed']=certificate(np.column_stack((J,mix)),p)
            out['J_mixed_pure']=certificate(np.column_stack((J,mix,quad)),p)
    # A separate coefficient evaluation at x+t e checks the bilinear
    # second derivative, including sign and factor 2.
    if e is not None:
        rt,_=S.evaluate((x+3*e)%p)
        assert np.array_equal(rt,(9*quad)%p)
        out['quadratic_evaluation_check']=True
    out['seconds']=round(time.time()-ts,3)
    return out


def mhs_seed(S,name):
    L,p=S.L,S.p
    if name.startswith('exception_'):
        sys.path.insert(0,str(ROOT/'swarm/X20'))
        sm=module('x21_exception_seed','swarm/X20/exceptional_seeds.py')
        old,x=(sm.rotation_seed if name=='exception_rotation' else sm.translation_seed)(L,p)
    else:
        seedmod=module('x21_mhs_seed','swarm/X18/seeds.py')
        if name=='scaled':old,x=seedmod.scaled_seed(L,p)
        elif name=='generic_screw':old,x=seedmod.seed(L,p,h='1/2',c=2,a='3/2',b='1/3',z0='1/5')
        else:old,x=seedmod.seed(L,p,h={'rotation':0,'screw':1}[name])
    return S.pack_seed(old,x)


def first_weights(degree,p):
    """Exact coefficient of t in a polynomial of degree <= degree,
    from its evaluations at 0,...,degree (Lagrange interpolation)."""
    return [-sum(pow(j,-1,p) for j in range(1,degree+1))%p]+[
        (-1)**(j+1)*comb(degree,j)*pow(j,-1,p)%p for j in range(1,degree+1)]


def run_mhs(L,p,name):
    ts=time.time();S=MHS(L,p)
    x=mhs_seed(S,name)
    r,J,strain=S.evaluate(x,strain=True);assert not np.any(r),'nonzero independent cleared MHS residual'
    out=dict(system='MHS_cleared',L=L,prime=p,seed=name,unknowns=S.n,rows=len(r),seed_residual_zero=True,J=certificate(J,p))
    if name.startswith('exception_') and L>=10:
        V=ns(J,p);SV=(strain@V)%p
        assert nmod_mat(SV.tolist(),p).rank()==1
        T=(V@ns(SV,p))%p
        e=V[:,next(j for j in range(V.shape[1]) if np.any(SV[:,j]))]
        # The cleared equations have total polynomial degree <= L+3 in
        # their unknowns, so J(x+t e) has degree <= L+2. Interpolation
        # computes H(e,.) EXACTLY, independent of second-order AD code.
        H=np.zeros_like(J)
        for t,w in enumerate(first_weights(L+2,p)):
            _,Jt=S.evaluate((x+t*e)%p)
            H=(H+w*Jt)%p
        mixed=(H@T)%p;pure=(H@e)%p
        out.update(TN_dimension=T.shape[1],normalized_strain_rank=1,
                   hessian_method='exact polynomial interpolation of independently assembled Jacobians')
        out['J_mixed']=certificate(np.column_stack((J,mixed)),p)
        out['J_mixed_pure']=certificate(np.column_stack((J,mixed,pure)),p)
    out['seconds']=round(time.time()-ts,3)
    return out


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=40009)
    ap.add_argument('--cases',default='vacuum:9:simple,vacuum:10:simple')
    ap.add_argument('--out',default='independent_ranks');args=ap.parse_args()
    OUT.mkdir(exist_ok=True);results=[]
    import sympy
    assert sympy.isprime(args.prime)
    for case in args.cases.split(','):
        kind,level,name=case.split(':');L=int(level)
        print('START',case,'prime',args.prime,flush=True)
        rec=run_vacuum(L,args.prime,name,name in ('gaussian','resonance')) if kind=='vacuum' else run_mhs(L,args.prime,name)
        results.append(rec)
        (OUT/(args.out+'.json')).write_text(json.dumps(results,indent=2)+'\n')
        print(json.dumps({k:(dict(rank=v['rank'],det_mod_p=v['det_mod_p']) if isinstance(v,dict) and 'rank'in v else v) for k,v in rec.items()}),flush=True)
    print('ALL INDEPENDENT CERTIFICATES COMPLETED',flush=True)


if __name__=='__main__':main()
