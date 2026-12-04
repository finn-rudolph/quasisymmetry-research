"""Conic pencil controlling the last two free coefficients of strict invariant shear."""
from fractions import Fraction as Q
from hodograph import context,generate
from pure_resultant import norm,clean

names,T,cast=context(0,None)
rows,_=generate(10,T,cast,verify=False)
assert names==['b1','v0','b2','s1','v1','c','ell','g']
ctx=rows[0][2].context();b1,v0,b2,s1,x,y,ell,g=ctx.gens()
def coefficients(row):
    data={}
    for e,k in row.terms():data.setdefault(e[4:6],{})[e[:4]+(0,0)+e[6:]]=k
    return {i:ctx.from_dict(f) for i,f in data.items()}
F=coefficients(rows[0][2]);G=coefficients(rows[1][2])
A=F[1,1];B=F[2,0];p=G[0,2];q=G[1,1];r=G[2,0]
assert A==2*ell/3 and p==2*g*ell**2/9
beta=176*b1+2552*ell**2*g-6665*ell*g-1861*g-192*ell-430
assert (B**2*p-A*B*q+r*A**2)*ell*g==beta*A**2*p
print('ell*g times X^2 coefficient',beta,flush=True)
print('b1 coefficient',beta.derivative(0),flush=True)
print('support F',sorted(F),'G',sorted(G),flush=True)
print('PASS')
