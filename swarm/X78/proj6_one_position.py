"""The homogeneous d->infinity chart when c=c(t), y=Dlog t, w=Dd.

At fixed generic t use weights d,y=1, w=2. Variables r=y/d,z=w/d²,
H_j=(t d/dt)^j(c)/c. C3 determines the normalized acceleration.
"""
import argparse
from collections import defaultdict
from pathlib import Path
import sys
import sympy as sp
from flint import fmpq, fmpq_mpoly_ctx

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'X73'))
from pole_symbols import RESIDUALS,PARAMS

vs=('r','z')+tuple('H'+str(i) for i in range(1,8))
R=fmpq_mpoly_ctx.get(vs)
r,z,*HH=R.gens()
h1,h2=HH[:2]
ZERO=R.constant(0);ONE=R.constant(1)
centre=1-r/2
Dy=2*(centre*centre+z)
Dw=-2*h1*r*z-h1*Dy-h2*r*r-(20-2*r)*(z+h1*r)/8+centre
rhs=[Dy-r*z,Dw-2*z*z]+[r*(w-h1*v) for v,w in zip(HH,HH[1:])]
def diff(f):
    return sum((p*f.derivative(j) for j,p in enumerate(rhs)),ZERO)
# variable -> [highest d-order, t exponent, c exponent, i exponent, normalized polynomial]
V=dict(K0=(0,0,0,0,ONE),Kb0=(0,-1,0,0,ONE),u0=(0,0,0,0,ONE),ub0=(0,1,0,0,ONE),
       g0=(1,0,0,0,centre),gb0=(1,-1,0,0,centre),I=(0,0,0,1,ONE))
for pref,w,et,ec,rate in [('Q',0,1,1,2+h1*r),('Qb',1,-1,0,z-2)]:
    jet=ONE
    for j in range(7):
        V[pref+str(j)]=(w+j,et,ec,0,jet)
        if j<6:jet=diff(jet)+(rate+j*z)*jet

def face(row):
    terms=RESIDUALS[row]
    dgs=[sum(V[k][0]*e for k,e in m if k in V) for _,_,m in terms]
    top=max(dgs)
    total=defaultdict(lambda:ZERO)
    for (n,de,m),dd in zip(terms,dgs):
        if dd!=top:continue
        nt=nc=ni=0
        other=[]
        f=R.constant(fmpq(n,de))
        for k,e in m:
            if k in V:
                _,t,c,i,p=V[k]
                nt+=t*e;nc+=c*e;ni+=i*e;f*=p**e
            else:other.append((k,e))
        total[nt,nc,ni%2,tuple(other)]+=f*(-1)**(ni//2)
    return top,{k:v for k,v in total.items() if v}

def to_expr(f):
    return sp.sympify(str(f).replace('^','**'),locals={k:sp.Symbol(k) for k in vs})

def at_r(f,n):
    return f.compose(R.constant(n),*R.gens()[1:])

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--r',default='0')
    ap.add_argument('--rows',nargs='+',default=['C3','L4_W11','L4_H03','L4_H30','L5_W12','L5_W21'])
    ns=ap.parse_args()
    for row in ns.rows:
        top,grp=face(row)
        print(row,'d degree',top,'groups',list(grp),flush=True)
        for k,f in grp.items():
            fr=at_r(f,fmpq(ns.r))
            print('terms',len(f),'r='+ns.r,len(fr),sp.factor(to_expr(fr)) if len(fr)<250 else '',flush=True)

if __name__=='__main__':main()
