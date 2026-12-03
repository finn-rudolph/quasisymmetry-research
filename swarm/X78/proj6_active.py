"""A moving isolated velocity direction with d and q-C/t constant on a leading orbit.

Assume d and R=q-C/t are nonconstant algebraically dependent, neither c,d,q
algebraic in t. C3 bounds the t powers of W=Dlog d. Extract the first
correction to the velocity-principal W11 and H03.
"""
from pathlib import Path
import sys
import sympy as s
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'X73'))
from pole_symbols import RESIDUALS,PARAMS

x,d,R,rho,C,delta=s.symbols('x d R rho C delta',nonzero=True)
t=x**4;q=R+C/t;c=q/d;e=-C/t;og,h=s.symbols('omG hF')
o=4+24*C
B=(delta*og+4*e+o/t+4*q-5/(2*t))*d+2*delta*e*t+h*og/t
B+=(-delta*og*q+16*e*e+4*e*q-e/t+o*q/t+4*q*q-5*q/(2*t))/d
assert set(s.expand(B).collect(x,evaluate=False))<={s.S.One,x**-4,x**-8}
W=sum(a*x**i for a,i in zip(s.symbols('Wm8 Wm4 W0 W1'),(-8,-4,0,1)))
Et=lambda p:s.expand(x*p.diff(x)/4)
Ed=lambda p:s.expand(d*p.diff(d)+rho*p.diff(R))
a0=c+d-delta*t/2;b0=a0+delta*t
s1=2*e/d-2*(c+d)
rot=2*(d-c)-delta*t
env={k:(s.Symbol(k),0) for k in PARAMS}
env.update(K0=(1,0),Kb0=(1/t,0),u0=(1,0),ub0=(t,0),I=(s.I,0),
           g0=(-s.Rational(1,2),a0),gb0=(-1/(2*t),b0/t),omF=(o,0))
for pref,sgn,base in [('Q',1,t*c),('Qb',-1,d/t)]:
    A=s.expand(base);Bv=s.S.Zero
    for j in range(7):
        env[pref+str(j)]=(A,Bv)
        nA=s.expand(Et(A)+(s.Rational(j,2)-sgn)*A)
        b_op=Et(Bv)+(s.Rational(j-1,2)-sgn)*Bv
        Bv=s.expand(b_op+W*Ed(A)+(j*s1+sgn*rot)*A)
        A=nA

def wt(k):return int(k.lstrip('Qb')) if k.startswith('Q') else int(k in ('g0','gb0'))
def top2(row):
    terms=RESIDUALS[row]
    dep=[sum(wt(k)*i for k,i in m) for _,_,m in terms]
    top=max(dep)
    f0=f1=0
    for (n,de,m),j in zip(terms,dep):
        if j<top-1:continue
        A,B=s.Rational(n,de),0
        for k,i in m:
            a,b=env[k]
            A,B=A*a**i,B*a**i+A*i*b*a**(i-1)
        if j==top:f0+=A;f1+=B
        else:f1+=A
    assert s.expand(f0)==0
    coeff=s.expand(f1).collect(x,evaluate=False)
    nn=sorted(((int(k.as_powers_dict()[x]),str(s.factor(v))) for k,v in coeff.items()),reverse=True)
    print(row,'y degree',top-1,'largest x powers',nn[:2],flush=True)
    return coeff

if __name__=='__main__':
    ww=top2('L4_W11')
    hh=top2('L4_H03')
    assert s.expand(ww[x**4]+108*s.I*R*delta)==0
    assert s.expand(hh[x**12]-9*R*delta)==0
