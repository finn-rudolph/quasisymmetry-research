"""Highest speed coefficients if omega_F=4 and c,d are algebraically dependent.

The quadrupole product q=cd varies and parametrizes the position curve.
Write W=D log(q), lambda= d log(c)/d log(q). Both quadrupole logarithmic
speeds are bounded/algebraic on a generic complete velocity curve.
"""
from collections import defaultdict
from pathlib import Path
import sys
import sympy as s

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'X73'))
from pole_symbols import RESIDUALS,PARAMS
x,c,d,delta,r,C=s.symbols('x c d delta r C',nonzero=True)
t=x**4
q=c*d
o,g,h=s.symbols('omF omG hF')
S,Y=c+d,c-d
A=2*S-delta*g*Y/(2*q)
B=(3*S+2*h*g)/(20*q)
W=A+B/t+C*x
Et=lambda p:x*p.diff(x)/4
assert s.expand(8*q*Et(W)-2*q*W+4*q*S+3*S/(2*t)+g*(h/t-delta*Y))==0
u=r*W-delta*t-2*Y
v=(1-r)*W+delta*t+2*Y
env={k:s.Symbol(k) for k in PARAMS}
env.update(K0=1,Kb0=1/t,u0=1,ub0=t,g0=-s.Rational(1,2),gb0=-1/(2*t),omF=4,I=s.I)
for pref,unit,rate in [('Q',t*c,u),('Qb',d/t,v)]:
    env[pref+'0']=unit
    for j in range(1,7):
        env[pref+str(j)]=unit*rate
        rate=s.expand(Et(rate)+s.Rational(j-1,2)*rate)

def wt(k):
    if k.startswith('Q'): return max(int(k.lstrip('Qb'))-1,0)
    return int(k in ('g0','gb0'))
for row in ('L4_W11','L4_H03','L4_H12','L4_H21','L4_H30','L5_W12','L5_W21','L5_H04','L5_H22','L5_H40'):
    terms=RESIDUALS[row]
    dep=[sum(wt(k)*i for k,i in mon) for n,de,mon in terms]
    top=max(dep)
    f=sum(s.Rational(n,de)*s.prod(env[k]**i for k,i in m) for (n,de,m),w in zip(terms,dep) if w==top)
    co=s.expand(f).collect(x,evaluate=False)
    assert not co
    has_jet=lambda m:any(k.startswith('Q') and int(k.lstrip('Qb'))>0 for k,i in m)
    assert all(not has_jet(m) for (_,_,m),w in zip(terms,dep) if w==top),row
    a0=c+d-delta*t/2
    b0=a0+delta*t
    f=0
    for (n,de,m),w in zip(terms,dep):
        if w<top-1:continue
        val=s.Rational(n,de)*s.prod(env[k]**i for k,i in m)
        if w==top:
            val*=sum(i*(-2*a0 if k=='g0' else -2*b0) for k,i in m if k in ('g0','gb0'))
        f+=val
    co=s.expand(f).collect(x,evaluate=False)
    print(row,'degree',top-1,'Euler coefficients',[(str(k),str(s.factor(v))) for k,v in co.items()],flush=True)
