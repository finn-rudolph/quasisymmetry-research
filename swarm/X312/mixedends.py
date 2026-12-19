"""The derivative of the tilt entry removes fast ordinary poles.

SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/mixedends.py
The only imports from X152 are its exact log-lift routines.
"""
import sys
import traceback
from pathlib import Path
from flint import fmpq as Q, fmpz, nmod_poly
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'X152'))
from elimh import rows,change


def extra(a,iv):
    # k, b, q represent n^2 r^2 times K, iA and F-K/4, respectively.
    k=[a.red(a.g0*sum((a.U[i]*a.U[j-i] for i in range(j+1)),a.z)) for j in range(5)]
    b=[a.red(sum((k[i]*a.X[j-i] for i in range(j+1)),a.z)) for j in range(5)]
    q=[a.red(k[j]/4-sum((b[i]*a.X[j-i] for i in range(j+1)),a.z)/2+(a.F*a.G/2 if j==4 else a.z)) for j in range(5)]
    p=[a.red(-(2-j)**2*q[j]+Q(2-j,2)*b[j]+k[j]/4) for j in range(5)]
    return {'P'+str(j):a.sub(p[j]-a.E**(j-2)*p[4-j],I=iv) for j in (3,4)}


def minors():
    a,e,iv=rows(3,4)
    e.update(extra(a,iv))
    print("first cosine",a.A,"no restriction on D")
    e,sub=change(a,e)
    tf=[(0,0),(1,0),(0,1),(2,0),(1,1)]
    e['Pf']=e['P3']*a.F
    mat={}
    for k,x in e.items():
        assert all((m[a.idx['T']],m[a.idx['F']]) in tf for m in x.to_dict())
        mat[k]=[a.coeff(x,T=i,F=j) for i,j in tf]

    @lru_cache(None)
    def det(ks):
        if not ks:return a.one
        return a.red(sum(((-1)**(len(ks)-1+i)*mat[k][len(ks)-1]*det(ks[:i]+ks[i+1:]) for i,k in enumerate(ks)),a.z))

    pol=[]
    for label in ('M3M4H4Z4Pf','M3M4H4Z4P3','M3M4H4Z4P4+M3M4H4P3Pf'):
        p=sum((det(tuple(s[i:i+2] for i in range(0,len(s),2))) for s in label.split('+')),a.z)
        assert all(not u or name in ('D','W','g') for name,u in zip(a.names,p.degrees()))
        t={tuple(int(m[a.idx[s]]) for s in ('D','W','g')):v for m,v in p.to_dict().items()}
        w=max(j for i,j,k in t)
        d=max(i+j for i,j,k in t)
        print(label,"W degree",w,"total",d,"over Q(g)",len(t),"rational coefficients")
        pol.append((t,w,d))
    return pol


def reduction(p,r,pol):
    t,w,d=pol
    cs=[[0]*(d+1) for _ in range(w+1)]
    for (i,j,k),v in t.items():
        assert k<=1
        cs[j][i]+=int(v.p)*pow(int(v.q),-1,p)*r**k
    return [nmod_poly([x%p for x in z],p) for z in cs]


def project(p,r,left,right,loss=0):
    a,m,x=left
    b,n,y=right
    bound=m*y+n*x-m*n-loss
    f=reduction(p,r,left)
    g=reduction(p,r,right)
    u=nmod_poly([],p)
    v=nmod_poly([1],p)
    pts=[]
    for t in range(bound+8):
        if not f[-1](t) or not g[-1](t):continue
        z=nmod_poly([h(t) for h in f],p).resultant(nmod_poly([h(t) for h in g],p))
        if len(pts)<=bound:
            u+=v*((z-u(t))/v(t))
            v*=nmod_poly([-t,1],p)
        pts.append((t,z))
        if len(pts)==bound+3:break
    assert len(pts)==bound+3 and all(u(t)==z for t,z in pts)
    assert u.degree()==bound
    return u


def main():
    pol=minors()
    for p,r in ((65519,30538),(65497,28398)):
        assert fmpz(p).is_prime() and not (1228*r*r-172*r-3)%p
        print("p,g",p,r)
        res=[project(p,r,pol[0],x) for x in pol[1:]]
        for x in res:print("projection attained bound",x.degree())
        z,x,y=res[0].xgcd(res[1])
        assert z==x*res[0]+y*res[1] and z==nmod_poly([1],p)
        print("Bezout checked, gcd degree",z.degree())
    print("All checks passed. Full-degree reduction certifies no common zero in characteristic zero.")


if __name__=="__main__":
    try:main()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
