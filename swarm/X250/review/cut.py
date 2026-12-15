"""Independent calculation from ShellChecks.lean, Lie.lean and Projective.lean.
swarm/sw run X250 swarm/X250/review/cut.py
"""
from flint import fmpz_mpoly_ctx, nmod_mat
import sympy as sp

def forms(x,u,v,a,b,s):
    # ShellChecks.cubic ... base
    Q = (-45*x**3*(u+a) + x*x*(32*u*u-98*u*a-42*v*v-26*v*b+20*a*a-14*b*b)
         +x*(40*u**3+72*u*u*a-40*u*v*v-156*u*v*b-80*u*a*a-20*u*b*b-52*v*v*a
             +12*v*a*b-24*v*s-32*a**3-32*a*b*b-8*b*s)
         -64*u**4+176*u**3*a+64*u*u*v*v-144*u*u*v*b-16*u*u*b*b-112*u*v*v*a
         -208*u*v*a*b-128*u*v*s-8*u*a**3+8*u*a*b*b-8*u*b*s+16*v**3*b
         +128*v*v*a*a+32*v*v*b*b+88*v*a*a*b+56*v*a*s+8*v*b**3+32*a**4+8*s*s)
    D = [2*x*x,2*(a*u-b*v),2*(a*v+b*u),-4*a*a+x*(u+a)+4*u*a,2*s,
         -8*a*s-5*x*x*(v+b)-9*x*u*b-13*x*v*a-12*x*a*b-5*x*s-20*u*a*b-4*u*s+4*v*b*b]
    return Q,D

def cones():
    x,u,v,a,b,s = z = sp.symbols('x u v a b s')
    q,d = forms(*z)
    for fs in ([x,u,v,s*s+4*a**4],
               [x,a,s+2*u*b,(b+2*v)**2-2*(u*u+v*v)],
               *([v+j*u,b-j*(a+2*u),(x+4*u)*a+x*u,2*s-j*(x*u+x*a+4*u*a-4*a*a-8*u*u)]
                 for j in (sp.I,-sp.I))):
        B = sp.groebner(fs,*z,domain=sp.QQ_I)
        for f in [q]+[sum(e*g.diff(t) for t,e in zip(z,d)) for g in fs]:
            assert B.reduce(sp.expand(f))[1]==0
    print('Q and field tangency verified on V, A and both signs of I')

def monomials(w):
    return [(i,j,k,w-i-j-k-2*m,m) for m in range(w//2+1)
            for i in range(w-2*m+1) for j in range(w-2*m-i+1) for k in range(w-2*m-i-j+1)]

def section():
    x,u,v,a,b,s = z = fmpz_mpoly_ctx.get(['x','u','v','a','b','s']).gens()
    q,d = forms(*z)
    reserve = {(0,0,0,15,0),(0,0,0,13,1),(0,15,0,0,0),(0,14,1,0,0),
               (15,0,0,0,0),(14,1,0,0,0),(14,0,0,1,0),(13,2,0,0,0)}
    cols = {e:i for i,e in enumerate(sorted(set(monomials(15))-reserve))}
    mod=1009
    assert sp.isprime(mod) and len(cols)==2152
    M=nmod_mat(2571,len(cols),mod)
    row=0
    for n in range(10):
        cut=q.compose(x,u,v,a,x+v,s).to_dict()
        terms=[]
        for (i,j,k,l,r,h),c in cut.items():
            assert not r and i+j+k+l+2*h==n+4
            terms.append((i,j,k,l,h,int(c)%mod))
        for a1,a2,a3,a4,a5 in monomials(11-n):
            for i,j,k,l,h,c in terms:
                col=cols.get((a1+i,a2+j,a3+k,a4+l,a5+h))
                if col is not None: M[row,col]=c
            row+=1
        if n!=9: q=sum(e*q.derivative(i) for i,e in enumerate(d))
    rk=M.rank()
    print('restricted matrix after deleting the eight monomials',row,len(cols),'mod',mod,'rank',rk)
    assert row==2571 and rk==2152

if __name__=='__main__':
    cones()
    section()
