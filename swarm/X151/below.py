"""Jets at an all-bounded curvature pole, using x,p,T."""
from top_inf import load,group,coeff,J,sy
from indicial import fac
from sympy import Rational as rat
n,H,Z,W,E,B,C,D,d,b=sy.symbols('n H Z W E b20 c12 c30 d b11')
r=sy.Symbol('r')
def head(src):
    a,F=src
    env=dict(k=1,ki=1,nu=n,ni=1/n,b02=B+E,b11=0,j2=n*H,pp=2-2*B+2*E-d,I2=W/n,x=J*n,P0=J*n*(1+r),T0=Z/n)
    env.update({f'{k}{j}':0 for k in 'PT' for j in range(1,9)})
    f={}
    for key,h in F.items():
        w=group(a,h,k=1,ki=-1)
        u=coeff(a,w[max(w)],env)
        f[key]=u
        print(key,max(w),u,flush=True)
    for v in (-1,-rat(1,2)):
        print('at',v,flush=True)
        su={r:v,E:v+rat(1,2)}
        if v==-1:su[Z]=0
        for key,u in f.items():
            print(key,fac(u.subs(su)),flush=True)
if __name__=='__main__':head(load(3))
