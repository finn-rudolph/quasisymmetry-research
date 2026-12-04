"""Entire reflected rotational Jordan sector, normalized u=1 and arbitrary even flux."""
import argparse
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from round_shear import HERE
from angular_pencil import Rat,simplify
from real_exponent import Poly,mon,setup,poisson,power,compose,inverse_radius,aux
from pure_resultant import clean,norm,necessary_res

def build(n,p,especial=None,verify=True):
    # At fixed ell retain each resonant profile automatically.
    names=(['ell'] if especial is None else [])+['g','v']
    if especial==1:names.append('s')
    if especial==Q(1,3):names.append('v1')
    raw,gens=setup(names,p);Rat.raw=staticmethod(raw);Rat.one=raw(1);cast=Rat.cast
    par=dict(zip(names,map(cast,gens)))
    ell=cast(especial) if especial is not None else par['ell'];g=par['g']
    Poly.scalar=staticmethod(cast);Poly.degree=n
    W=mon(ell/2,2)+mon(Q(1,2),0,2);w2=Poly(W)
    A=mon(1)+mon(1,1);Z=mon(-1,0,1)
    S=[cast(0)]*n;V=S.copy();S[0]=-ell-1
    out=[];den=[]
    for m in range(3,n+1):
        Poly.degree=m;j=m-2
        R,Ri=mon(1)+mon(1,1),inverse_radius()
        T,U,N=aux(W,A,Z)
        A+=simplify((R*N*g).hom(m-1))
        Z+=simplify((-A.dx()-N*g).hom(j).int_y())
        def closure():
            T,U,N=aux(W,A,Z)
            return simplify((T.dy()-U.dx()+Ri*U-Ri*Ri*(2*(ell-1))).hom(j))
        q,r=W.dx(),W.dy();sq=(q*q+r*r)*g
        base=poisson(m,(Ri*q-compose(S,W)*(1+sq)-compose(V,W)*(R*R-1-sq)).hom(j))
        W+=simplify(base)
        src=-power(w2,j//2)
        if m%2:src*=mon(2,1)
        def trace(f):return f.dx().dx()+f.dy().dy()
        def act(f):return (f.dx().dx()-f.dy().dy())*2
        before=closure()
        lhs=trace(before)
        col=act(src)
        unit=next(((l,z) for l,z in sorted(col.items(),reverse=True) if z),None)
        if m==3:fresh=par['v']
        elif unit is None:
            fresh=par[{4:'s',5:'v1'}[m]]
        else:
            key,z=unit
            fresh=(-lhs.get(key,cast(0))/z).reduce()
            if not z.n.is_constant():den.append(z.n)
        W+=simplify(poisson(m,src)*fresh)
        (V if m%2 else S)[j//2]=fresh
        F=closure()
        c=(-F.get((j,0),cast(0))/(4*m*(m-1))).reduce()
        for y in range(0,m+1,2):W+=mon(c*((-1)**(y//2)*comb(m,y)),m-y,y)
        W=simplify(W)
        F=closure()
        assert not F.get((j,0)) and all(y%2==0 for _,y in F)
        left=simplify(trace(F))
        if unit is not None and m>=4:assert not left.get(unit[0])
        if verify:
            q,r=W.dx(),W.dy();sq=(q*q+r*r)*g
            assert not (W.dx().dx()+W.dy().dy()-Ri*q+compose(S,W)*(1+sq)+compose(V,W)*(R*R-1-sq)).hom(j)
            T,U,N=aux(W,A,Z)
            assert not (A-R*(1+N*g)).hom(m-1)
            assert not (Z.dy()+A.dx()+N*g).hom(j)
        for (_,y),z in sorted(left.items()):
            if z:out.append((m,y,norm(z.n,p)))
    return names,out,den

def solve(n,p,ell0):
    names,rows,den=build(n,p,ell0)
    ctx=rows[0][-1].context();vs=dict(zip(names,ctx.gens()))
    units=[vs['g'],vs['v']]
    if 'ell' in vs:units.append(vs['ell'])
    for pol in den:
        for f,_ in pol.factor()[1]:
            if not any(f==z for z in units):units.append(f)
    fs=[clean(f,units,p) for _,_,f in rows]
    print('vars',names,'pivots',list(map(str,units)),'rows',[(m,y,tuple(map(int,f.degrees()))) for (m,y,_),f in zip(rows,fs)],flush=True)
    if len(names)==2:
        out=None
        for (i,a),(j,b) in combinations(enumerate(fs),2):
            H=clean(necessary_res(a,b,1),units,p)
            if not H:continue
            out=H if out is None else norm(out.gcd(H),p)
            print('res',i,j,H.degrees()[0],'gcd',out.degrees()[0],flush=True)
            if out.is_constant():print('PASS unit');return True
    elif len(names)==3:
        proj=[];out=None
        for (i,a),(j,b) in combinations(enumerate(fs),2):
            H=clean(necessary_res(a,b,2),units,p)
            if not H:continue
            print('res',i,j,'degrees',H.degrees()[:2],flush=True)
            for f in proj[:3]:
                chart_units=units+([vs['ell']+1] if 'ell' in vs else [])
                z=clean(necessary_res(f,H,1),chart_units,p)
                if not z:continue
                out=z if out is None else norm(out.gcd(z),p)
                print('outer',z.degrees()[0],'gcd',out.degrees()[0],flush=True)
                if out.is_constant():print('PASS unit');return True
            proj.append(H)
    print('UNFINISHED final gcd',out.factor() if out is not None and out.total_degree()<60 else 'large/none',flush=True)
    return False

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=0);ap.add_argument('--ell',type=Q)
    ap.add_argument('--n',type=int,default=9);a=ap.parse_args()
    if not solve(a.n,a.prime,a.ell):raise SystemExit(3)
