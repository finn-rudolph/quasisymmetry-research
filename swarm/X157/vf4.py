from vf2 import variants,source,fmpq
from zero_norm import coeff
from vrows import group
import sympy as s
from flint import fmpq_mpoly_ctx
a=variants(source(),9)
R=a.rr
g=a.g
Z,t,P,I,d,c30,W=[g[k] for k in "Z t I6 I2 d c30 W".split()]
def f(v):return s.factor(coeff(a,v,{}))
def redz(v,z2):
    while v and v.degrees()[a.idx['Z']]>=2:
        q,r=divmod(v,Z**2);v=q*z2+r
    return v
for h in (0,fmpq(-7,8)):
    br=dict(c30=a.one/6-3*h*a.one/8,d=a.one*h)
    x={j:a.map(v,**br) for j,v in R.items()}
    E=x['M7']-fmpq(8,3)*Z*x['M5']
    piv=a.pivot(E,'R')
    E=a.map(x['M5'],R=piv)
    z2=Z**2-E/24
    print('d=',h,'R',f(piv),'z2',f(z2))
    out=[]
    for k,v in x.items():
        y=redz(a.map(v,R=piv),z2)
        if not y:continue
        wz=dict(t=1,Z=2,H=-1)
        v=group(a,y,**wz)
        deg=max(v)
        print(k,deg,len(y),f(v[deg]))
        if k in ('M9','N8'):out.append(v[deg])
    print("det",f(out[0]*out[1].derivative(a.idx['Z'])-out[1]*out[0].derivative(a.idx['Z'])))
