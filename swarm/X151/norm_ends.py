from norm_faces import *
from pathlib import Path
from math import factorial
from itertools import combinations
m=sy.Symbol("m")
def get():
    src=Path(__file__).with_name("norm_faces.txt").read_text().splitlines()
    vals={k:sy.sympify(h,locals=dict(I=J)) for k,_,h in (x.split(" ",2) for x in src[6:])}
    return {key:f.subs({k:1,z:0,n:1})/J if key=='C' else f.subs({k:1,z:0,n:1}) for key,f in vals.items()}
def test(F=None,L=4):
    if F is None:F=get()
    names=['Q','C','M','C43','C42','Q4'][:L]
    env={sy.Symbol(f'r{j}'):factorial(j)*w**j for j in range(1,8)}
    env.update({sy.Symbol(f'f{j}'):g*sy.prod((1-y)*a+(i-1)*w for i in range(j)) for j in range(1,8)})
    print("finite y!=0, g pole",flush=True)
    h0=[]
    for key in names:
        f=F[key]
        z0=sy.factor(f.diff(g)) if False else sy.expand(f.subs(env,simultaneous=True))
        h0.append(z0)
    for y0 in (y,0):
        p=[sy.factor(f.subs(w,y).coeff(g) if y0==y else f.subs(y,0).coeff(g)) for f in h0]
        print('pole',y0,flush=True)
        for key,h in zip(names,p):print(key,len(str(h)),str(h)[:260],flush=True)
        vv=y if y0==y else w
        for t in [vv,a]:
            q=0
            for j,h in enumerate(p[1:]):
                q=sy.gcd(q,sy.resultant(p[0],h,t))
                print(t,j+1,sy.factor(q),flush=True)
        p=[sy.factor(f.subs({w:y,a:2})) if y0==y else sy.factor(f.subs({a:2,y:0})) for f in h0]
        print('finite',y0,flush=True)
        for key,h in zip(names,p):print(key,len(str(h)),str(h)[:280],flush=True)
        if y0==y:
            p=[sy.factor(sy.cancel(sy.resultant(p[0],h,d)/y**2)) for h in p[1:]]
        q=0
        for j,h in enumerate(p[1:]):
            q=sy.gcd(q,sy.resultant(p[0],h,g))
            print(j+1,sy.factor(q),flush=True)
    env={sy.Symbol(f'r{j}'):sy.rf(1+m,j)*y**j for j in range(1,8)}
    env.update({sy.Symbol(f'f{j}'):g*sy.rf(-a-1-m,j)*y**j for j in range(1,8)})
    print('y pole',flush=True)
    for key in names:
        h=sy.expand(F[key].subs(env,simultaneous=True))
        for scale in [h.coeff(g),h.subs(g,0)]:
            p=sy.Poly(scale,y)
            print(key,p.degree(),sy.factor(p.LC()),flush=True)
if __name__=='__main__':
    import sys
    test(L=int(sys.argv[1]) if len(sys.argv)>1 else 4)
