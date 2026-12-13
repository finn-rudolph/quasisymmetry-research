from logharm import Harm
from transfer import *
from itertools import combinations
from flint import fmpq as Q


def rows(case=3,n=5):
    r,F=raw(3)
    a=Harm(case,(r,reduced(r,F)),n,True)
    eq={}
    for j in range(n+1):
        f=a.step(j)
        for k,v in f.items():
            if not v or (k=='H' and j<=2) or (k=='Z' and j<=3):continue
            eq[k+str(j)]=v
    d=a.diff(a.evaluate(2)['H'],'R')
    assert a.red(d*a.inv(d))==1
    print('H2 derivative',d)
    iv=a.solve(eq.pop('M2'),'I')
    eq={k:a.sub(v,I=iv) for k,v in eq.items()}
    return a,eq,iv


def change(a,eq):
    q=eq.pop('Q3')
    u=a.diff(q,'E')
    v=a.diff(q,'R')
    w=a.sub(q,E=a.z,R=a.z)
    uv=a.diff(u,'D')
    vv=a.diff(v,'D')
    z=a.inv(a.red(u*vv-v*uv))
    alpha=a.red(z*vv)
    beta=a.red(-z*uv)
    assert a.red(alpha*u+beta*v)==1
    T=a.g['T']
    t=dict(E=a.red(-alpha*w+v*T),R=a.red(-beta*w-u*T))
    assert not a.sub(q,**t)
    out={k:a.sub(p,**t) for k,p in eq.items()}
    return out,t


def eliminate(a,eq,s,v):
    num=a.sub(-eq[s],**{v:a.z})
    den=a.diff(eq[s],v)
    assert not a.diff(den,v)
    out={}
    for k,f in eq.items():
        d=int(f.degrees()[a.idx[v]])
        z=sum((a.coeff(f,**{v:j})*num**j*den**(d-j) for j in range(d+1)),a.z)
        z=a.red(z)
        if z:out[k]=z
    assert s not in out
    return out,den


def norm(a,p):
    h,j,k=[a.coeff(a.poly,g=i) for i in range(3)]
    return a.red(p*a.sub(p,g=-a.g0-j//k))


def display(a,eq):
    for k,p in eq.items():
        print(k,len(p),[(s,h) for s,h in zip(a.names,p.degrees()) if h],flush=True)


def det(a,x,y,z):
    i,j,k=x
    d,e,f=y
    u,v,w=z
    return a.red(i*(e*w-f*v)-j*(d*w-f*u)+k*(d*v-e*u))


def multiple(a,eq):
    mat={k:[a.coeff(p,T=j) for j in range(3)] for k,p in eq.items()}
    assert all(p.degrees()[a.idx['T']]<=2 for p in eq.values())
    out={}
    for k in combinations(mat,3):
        p=det(a,*(mat[z] for z in k))
        if p:out[''.join(k)]=p
    return out



