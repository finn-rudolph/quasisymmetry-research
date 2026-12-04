"""Unrestricted nonzero exponent on reflected class T, both axis strain entries nonzero."""
import argparse
from fractions import Fraction as Q
from reflected_jordan import Local,Poly,mon,setup,aux,compose,inverse_radius,integrate
from pure_resultant import norm

def build(n,p,fixed=None,verify=True,asymmetric=False):
    fixed=fixed or {}
    keys=('h','s','ell','g','j','x') if asymmetric else ('h','s','ell','g','v','x')
    names=[k for k in keys if k not in fixed]
    raw,gens=setup(names,p);rr=dict(zip(names,gens));rr.update((k,raw(q)) for k,q in fixed.items())
    Local.modulus=None;Local.cast_base=staticmethod(raw)
    Local.units=[(names.index(k),rr[k]) for k in ('g','v','x') if k in names]
    cast=Local.cast;Poly.scalar=staticmethod(cast);Poly.degree=n
    H2,S1,ell,g,X=[cast(rr[k]) for k in ('h','s','ell','g','x')]
    rho=1/X;mu=rho-1
    v=mu/g if asymmetric else cast(rr['v'])
    K=g if asymmetric else mu/v
    L_over_w=K/g
    M=(v+ell-1)*X
    W=mon(ell/2,2)+mon(cast(1)/2,0,2);w2=Poly(W)
    ar=mon(X)+mon(1,1);ai=mon(K*M,0,1)
    zr=mon(-1,0,1);zi=mon(2-K*M,1)
    S=[cast(0)]*n;V=S.copy();S[0]=-ell-1
    out=[]
    for m in range(3,n+1):
        j=m-2;Poly.degree=m
        R,Ri=mon(1)+mon(1,1),inverse_radius()
        tr,ur,nr=aux(W,ar,zr);ti,ui,ni=aux(W,ai,zi)
        ar+=integrate(ar*Ri*rho-ti*(g*v)+R*nr.dx()*g,
                      zr*Ri*mu-ui*(g*v)+R*nr.dy()*g,m-1)
        ai+=integrate(ai*Ri*rho-tr*K+R*ni.dx()*g,
                      (zi*mu+K*M)*Ri-ur*K+R*ni.dy()*g,m-1)
        zr+=(-ar.dx()-nr*g).hom(j).int_y()
        zi+=(-ai.dx()-ni*g).hom(j).int_y()
        def closures():
            tr,ur,nr=aux(W,ar,zr);ti,ui,ni=aux(W,ai,zi)
            even=(tr.dy()-ur.dx()+ur*Ri*rho-ni.dy()*(g*v)+zi.dx()*Ri*v-(zi*v+M)*Ri*Ri*(1+rho)).hom(j)
            odd=(ti.dy()-ui.dx()+ui*Ri*rho-nr.dy()*K+zr.dx()*Ri*L_over_w-zr*Ri*Ri*(L_over_w*(1+rho))).hom(j)
            return even,odd
        re,im=closures()
        def at(f,y):return f.get((j-y,y),cast(0))
        top=Poly()
        for (a,b),c in im.items():
            assert asymmetric or b%2==1
            top+=mon(-c/(4*(a+1)*(b+1)),a+1,b+1)
        wh=mon(-cast(m-1)/8,m-2,2)
        def diff(f):return (f.dx().dx()-f.dy().dy())*2
        def lap(f):return f.dx().dx()+f.dy().dy()
        rh=diff(wh)+mon((m-1)*v,j);gh=lap(wh)
        re+=diff(top)
        q,r=W.dx(),W.dy();sq=(q*q+r*r)*g
        gs=(lap(top)-Ri*q+compose(S,W)*(1+sq)+compose(V,W)*(R*R-1-sq)).hom(j)
        pc=mon(2,1) if m%2 else mon(1)
        for _ in range(j//2):pc*=w2
        if asymmetric:
            wo=mon(-L_over_w/4,m-1,1)
            go=lap(wo)
            co=diff(wo)+mon((m-1)*j,m-3,1)
            J=cast(rr['j']) if m==3 else -at(gs,1)/at(go,1)
            top+=wo*J
            zr+=mon(J,m-1)
            gs+=go*J
            re+=co*J
        if m==3:
            H=H2
            f=(at(re-2*gs,0)+H*at(rh-2*gh,0))/(2*at(pc,0))
        elif m==4:
            f=S1
            H=-(at(re+2*gs,2)+2*f*at(pc,2))/at(rh+2*gh,2)
        else:
            H=-at(re,2)/at(rh,2);y=j-j%2
            f=-(at(gs,y)+H*at(gh,y))/at(pc,y) if m%2 else -(at(re+2*gs,y)+H*at(rh+2*gh,y))/(2*at(pc,y))
        top+=wh*H;zi+=mon(H,m-1);gs+=gh*H+pc*f;re+=rh*H
        (V if m%2 else S)[j//2]=f
        top+=mon(-at(gs,0)/(m*(m-1)),m);re+=mon(-2*at(gs,0),j);gs+=mon(-at(gs,0),j)
        if m%2==0 or asymmetric:
            top+=mon(-at(gs,j)/(m*(m-1)),0,m);re+=mon(2*at(gs,j),0,j);gs+=mon(-at(gs,j),0,j)
        W+=top
        if verify:
            a,b=closures()
            assert not b and not (a-re)
            q,r=W.dx(),W.dy();sq=(q*q+r*r)*g
            assert not ((lap(W)-Ri*q+compose(S,W)*(1+sq)+compose(V,W)*(R*R-1-sq)).hom(j)-gs)
        for label,F in [('even',re),('gs',gs)]:
            for (_,k),c in sorted(F.items()):
                out.append((m,label,k,c.f))
        print('m',m,'terms/degree',[(len(f),int(f.total_degree())) for z,_,_,f in out if z==m],flush=True)
    return names,out,(W,ar,ai,zr,zi,S,V)

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--n',type=int,default=8);ap.add_argument('--prime',type=int,default=40009)
    ap.add_argument('--fixed',default='');ap.add_argument('--no-verify',action='store_true');a=ap.parse_args()
    fixed={k:Q(v) for k,v in (z.split('=') for z in a.fixed.split(',') if z)}
    names,rows,fields=build(a.n,a.prime,fixed,not a.no_verify)
    print('vars',names,'pressure terms',len(fields[-1][0].f),'PASS')
