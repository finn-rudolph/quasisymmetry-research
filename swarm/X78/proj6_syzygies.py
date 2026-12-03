"""Lift exact syzygies of the fixed-position velocity-principal rows before X73 scaling.

At any position divide each output by its position unit, then homogenize it in
the four velocities. Every relation among the restrictions at h=0 yields a
new homogeneous polynomial by dividing the same combination of full rows by h.
The selected characteristic-zero relations are specialized at constant-free
G=0 only after forming the identity over Q[G].
"""
from math import comb
from pathlib import Path
import argparse
import sys
from flint import fmpq_mpoly_ctx,nmod_mpoly_ctx,fmpq

from proj6 import polynomials,run_check,hilbert_polynomial
from velocity_ends_finite import normalized_rows
from velocity_ends import LEVEL_FIVE
from qslib import singular

NAMES=('Xi',*LEVEL_FIVE)
DEG=(4,5,5,6,6,6,6,6)
EXP_T=(2,1,0,3,2,1,0,-1)


def boundary(order):
    (y,z,b,g),deriv,p0=normalized_rows()
    V=fmpq_mpoly_ctx.get(('a','x','y','z','g'))
    out={}
    for name,deg,tp,f in zip(NAMES,DEG,EXP_T,p0):
        for j in range(order+1):
            terms={}
            for (ny,nz,nb,ng),co in f.terms():
                na=deg+j-ny-nz-2*nb
                assert na>=0
                terms[na,ny,nz,2*nb,ng]=fmpq(int(co.p),int(co.q))
            out[name,j]=V.from_dict(terms)
            frame_weight=0 if name=='Xi' else int(name[-1])-int(name[-2])
            p=f* (y-2*tp-(deg+j)+frame_weight)
            f=deriv(f)+p
    return out


def affine_velocity_basis(rows,ring,imag,prime):
    # x=u+v, y=u-v, z²=eta=imag*z_old². No square root is needed.
    rr=nmod_mpoly_ctx.get(('a','x','y','z','h'),modulus=prime)
    a,x,y,z,h=rr.gens()
    half=pow(2,-1,prime)
    result={}
    for k,f in rows.items():
        total=rr.constant(0)
        for (aa,uu,vv,zz,hh),co in f.terms():
            assert zz%2==0
            total+=int(co)*pow(imag,-zz//2,prime)*a**aa*((x+y)*half)**uu*((x-y)*half)**vv*z**zz*h**hh
        result[k]=total
    return rr,result


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--prime',type=int,default=65537)
    ap.add_argument('--syzygy-order',type=int,default=0)
    ap.add_argument('--order',type=int,default=2)
    ns=ap.parse_args()
    assert ns.order>=ns.syzygy_order
    from sympy import sqrt_mod
    p=ns.prime;i=int(sqrt_mod(-1,p))
    P=boundary(ns.syzygy_order)
    r,rr=polynomials(p,ns.order,(1,3,5),level=5)
    R,F=affine_velocity_basis(rr,r,i,p)
    selected=[]
    for key,f in P.items():
        basis=R.from_dict({(*m[:4],0):int(co.p)*pow(int(co.q),-1,p) %p for m,co in f.terms() if m[4]==0})
        ff=F[key]
        at0=R.from_dict({m:int(co) for m,co in ff.terms() if m[-1]==0})
        m,coeff=next(iter(basis.terms()))
        scalar=int(at0.to_dict()[m])*pow(int(coeff),-1,p)%p
        assert scalar and basis*scalar==at0,key
        selected.append(ff*pow(scalar,-1,p))
    src=singular.ring(0,('a','x','y','z','g'),name='rq')+'\n'
    src+=singular.ideal(list(P.values()),variables=('a','x','y','z','g'),char=0)+'\n'
    src+='module S=syz(I); matrix M=S; matrix V=matrix(I)*M;\n'
    src+=singular.emit('syzygies','ncols(M)')+'\n'+singular.emit('error','size(ideal(V))')+'\n'
    src+='matrix M0=subst(M,g,0);\n'
    vs=R.names()
    src+=singular.ring(p,vs,name='rp')+'\n'
    src+=singular.ideal(list(F.values()),variables=vs,char=p,name='K')+'\n'
    src+=singular.ideal(selected,variables=vs,char=p,name='F')+'\n'
    src+='matrix T=imap(rq,M0); matrix V=matrix(F)*T; int j; poly e; int err=0; ideal E;\n'
    src+='for(j=1;j<=ncols(V);j++){e=V[1,j]/h;if(e*h!=V[1,j]){err++;}; E[j]=e;}\n'
    src+=singular.emit('division_error','err')+'\n'
    src+='ideal J=K,E; ideal GJ=std(J); ideal B=J,h; ideal GB=std(B);\n'
    for k,expr in [('dim','dim(GJ)'),('hilb','hilb(GJ,2)'),('bdim','dim(GB)'),('bhilb','hilb(GB,2)')]:
        src+=singular.emit(k,expr)+'\n'
    res=run_check(src)
    print('exact syzygies',res['syzygies'],'over Q[G] multiplication error',res['error'],'mod-p division error',res['division_error'],flush=True)
    assert res['error']==res['division_error']=='0'
    for d,k in [('dim','hilb'),('bdim','bhilb')]:
        dim,co=res[d],res[k]
        hp=hilbert_polynomial(co) if dim=='2' else sum(map(int,co.split(','))) if dim=='1' else 0
        print('cone dimension',dim,'Hilbert coefficients',co,'polynomial',hp,flush=True)

if __name__=='__main__':main()
