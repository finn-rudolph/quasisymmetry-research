from vf2 import variants,source,fmpq
from zero_norm import coeff
import sympy as s
a=variants(source(),9)
R=a.rr
g=a.g
Z,t,P,I,d,c30,W=[g[k] for k in "Z t I6 I2 d c30 W".split()]
h3=(4-9*d-24*c30)/8
L=R['N6']-fmpq(32,15)*R['M7']-fmpq(16,15)*Z*R['M5']
def f(v):return s.factor(coeff(a,v,{}))
print('computed',f(L))
br0=dict(t=a.zero,I6=3*I,c30=-(34*d+16)/48)
print('h3 !=0',f(a.map(L,**br0)))
br1=dict(c30=a.one/6-3*d/8)
print('h3=0',f(a.map(L,**br1)))
for ks in [('M6','N5'),('M8','N7'),('M9','N8')]:
    p,q=[a.map(R[k],**br1) for k in ks]
    print(ks)
    for s0 in ('R','Z','H'):
        print(s0,f(p.derivative(a.idx[s0])),f(q.derivative(a.idx[s0])))
