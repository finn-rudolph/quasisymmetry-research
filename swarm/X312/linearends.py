"""Log lift using a single ordinary cancellation at the linear pole."""
import sys
import traceback
from pathlib import Path
from flint import fmpq as Q, fmpz, nmod_poly
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'X152'))
from elimh import rows,change,display

def extra(a,iv):
    # k,b,f denote n^2 r^2 times K, iA and twice F, respectively.
    k=[a.red(a.g0*sum((a.U[i]*a.U[j-i] for i in range(j+1)),a.z)) for j in range(5)]
    b=[a.red(sum((k[i]*a.X[j-i] for i in range(j+1)),a.z)) for j in range(5)]
    f=[a.red(k[j]-sum((b[i]*a.X[j-i] for i in range(j+1)),a.z)+(a.F*a.G if j==4 else a.z)) for j in range(5)]
    # -2 D^2 K + 6 D(Kx) - 6n^2 f + 4n^2 K 
    p=[a.red((2*(2-j)**2+4)*k[j]+6*(2-j)*b[j]-6*f[j]) for j in range(5)]
    return {'P'+str(j):a.sub(p[j]-a.E**(j-2)*p[4-j],I=iv) for j in (3,4)}

def make():
    a,e,iv=rows(1,4)
    e.update(extra(a,iv))
    return a,e,iv


def lift():
    a,e,iv=make()
    e,sub=change(a,e)
    c=a.solve(e.pop("P3"),"C")
    e={k:a.sub(p,C=c) for k,p in e.items()}
    f=a.solve(e.pop("P4"),"F")
    e={k:a.sub(p,F=f) for k,p in e.items()}
    return a,e

def minorfun(a,e):
    fs=[e[k] for k in ('M3','M4','H4','Z4')]+[e[k]*a.g['T'] for k in ('M3','M4')]
    assert all(x.degrees()[a.idx['T']]<=3 for x in fs)
    mat=[[a.coeff(x,T=j) for j in range(4)] for x in fs]
    @lru_cache(None)
    def det(ks):
        if not ks:return a.one
        return a.red(sum(((-1)**(len(ks)-1+i)*mat[k][len(ks)-1]*det(ks[:i]+ks[i+1:]) for i,k in enumerate(ks)),a.z))
    def select(label):
        p=sum((det(tuple(int(s) for s in ix)) for ix in label.split('+')),a.z)
        assert all(not u or name in ('D','W','g') for name,u in zip(a.names,p.degrees()))
        t={tuple(int(m[a.idx[s]]) for s in ('D','W','g')):v for m,v in p.to_dict().items()}
        w=max(j for i,j,k in t)
        d=max(i+j for i,j,k in t)
        return t,w,d
    return select


def top_test(a,pol):
    W=a.g['W']
    fac=W**2-(Q(80317220976496,342350939045)*a.g0+Q(25373265728164674,199590597463235))*W-Q(2051242115906654161,3393040156874995)*a.g0-Q(12312853421017446889,37323441725624945)
    for t,w,d in pol:
        p=a.red(sum((c*W**j*a.g0**k for (i,j,k),c in t.items() if i+j==d),a.z))
        for j in range(w,1,-1):
            p=a.red(p-fac*W**(j-2)*a.coeff(p,W=j))
        assert not p
    print("All projected forms at D=infinity divisible by the same monic quadratic over Q(g)")

def main():
    from mixedends import project
    a,e=lift()
    display(a,e)
    select=minorfun(a,e)
    labels=("0124","0123+0145","0234")
    pol=[select(k) for k in labels]
    for k,(t,w,d) in zip(labels,pol):
        print(k,"total degree",d,"W degree",w,len(t),"rational coefficients")
    top_test(a,pol)
    for p,r in ((65449,28575),(65437,17855)):
        assert fmpz(p).is_prime() and not (8497225*r**2+14984849*r+5666416)%p
        print("p,g",p,r)
        res=[project(p,r,pol[0],x,loss=2) for x in pol[1:]]
        for x in res:print("projection attained bound",x.degree())
        z,x,y=res[0].xgcd(res[1])
        assert z==x*res[0]+y*res[1] and z==nmod_poly([1],p)
        print("Bezout checked, gcd degree",z.degree())
    print("PASS. Both first-amplitude cases excluded with no sharing or counting of ordinary poles.")

if __name__=="__main__":
    try:main()
    except Exception:
        traceback.print_exc()
        print("FAIL. Linear-pole test incomplete.")
        raise SystemExit(3)

