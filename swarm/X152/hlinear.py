from lres import *
from matfast import columns,calc
from modes import more
from flint import fmpz_poly
from itertools import combinations
def prepare(src,count):
    a,eq,iv=rows(1,4)
    f,b,o2=add(a,src)
    h2=a.red(a.g0*(2*a.U[2]+a.U[1]**2+a.X[2]+2*a.X[1]*a.U[1])-count*o2)
    k4=a.red(a.g0*(2*a.U[4]+2*a.U[1]*a.U[3]+a.U[2]**2-a.E**2)+2*count*a.F*a.E/Q(5,583))
    eq.update(K4=a.sub(k4,I=iv),b=b,h=h2)
    eq={k:a.sub(v,F=f) for k,v in eq.items()}
    v=a.solve(eq.pop('h'),'R')
    eq={k:a.sub(z,R=v) for k,z in eq.items()}
    assert a.red(3*a.diff(eq['Q3'],'E')-2*a.A)==0
    eq,den=eliminate(a,eq,'Q3','E')
    display(a,eq)
    return a,eq,den


def polys(a,eq):
    b=eq['b']
    c=a.g['C']
    pivot=a.inv(a.coeff(b,C=3))
    u=a.red(b*pivot)
    assert a.coeff(u,C=3)==1
    def lower(p):
        for j in range(int(p.degrees()[a.idx['C']]),2,-1):
            p=a.red(p-a.coeff(p,C=j)*c**(j-3)*u)
        return p
    v={}
    for k,p in eq.items():
        if k=='b':continue
        p=lower(p)
        for j in range(3):
            v[k,j]=[a.coeff(p,C=i) for i in range(3)]
            p=lower(p*c)
    mm={}
    for ix in combinations(v,3):
        f=det(a,*(v[i] for i in ix))
        if f:mm[ix]=f
    return mm

def check(src,count,start):
    a,eq,den=prepare(src,count)
    mm=polys(a,eq)
    print('minors',len(mm))
    print('min degrees',min(v.degrees()[a.idx['W']] for v in mm.values()))
    print('den',norm(a,den),flush=True)
    c=a.solve(den,'D')
    k=a.sub(c,g=-a.g0-a.coeff(a.poly,g=1)//a.coeff(a.poly,g=2))
    assert a.sub(den,D=k)
    G=a.z
    for p in list(mm.values())[:8]:
        t=norm(a,a.sub(p,D=k))
        G=G.gcd(t) if G else t
        if G.is_constant():break
    print('conjugate gcd',str(G)[:140],flush=True)
    h=None
    for N in range(start,start+6):
        mat=sum((columns(a,p,N) for p in mm.values()),[])
        if not mat:continue
        for idx in range(3):
            p=calc(mat,N,idx)
            if p is None:break
            h=p if h is None else h.gcd(p)
            print('gcd',h.degree(),flush=True)
        if h is not None and h.degree()<=150:break
    if h is not None:
        print([(p.degree(),str(p)[:140],j) for p,j in h.factor()[1]],flush=True)
    if h is None:raise SystemExit(3)
    assert G and G.is_constant()
    p=fmpz_poly([-127407800,-97221295,1193191])
    assert h==p**9
    d=a.g['D']
    z=1193191*d**2-97221295*d-127407800
    assert not a.sub(z,D=k) and not a.sub(z,D=c) and c!=k
    print('linear case excluded with',count,'ordinary poles')

if __name__=='__main__':
    try:
        src=more()
        for count in (1,2):check(src,count,10)
    except Exception:
        import traceback;traceback.print_exc()
        raise SystemExit(3)


