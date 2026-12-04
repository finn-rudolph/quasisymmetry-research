"""Opposite parity meridional components at i, arbitrary diagonal Hessian and imaginary strain ratio."""
import argparse
from fractions import Fraction as Q
from round_shear import HERE
import sys
sys.path.insert(0,str(HERE.parent/'X79'/'modes'))
from nonzero_jordan import Local,Poly,mon,setup,aux,compose,inverse_radius,integrate

def build(n,p,fixed=None,check=True,odd=False):
    fixed=fixed or {}
    basis=('ell','g','h','s','j') if odd else ('ell','g','k','h','s')
    names=[k for k in basis if k not in fixed]
    raw,roots=setup(names,p)
    rr=dict(zip(names,roots));rr.update((k,raw(z)) for k,z in fixed.items())
    Local.modulus=None
    Local.units=[(names.index(k),rr[k]) for k in ('g','k') if k in names]
    Local.cast_base=staticmethod(raw)
    cast=Local.cast;Poly.scalar=staticmethod(cast);Poly.degree=n
    ell,g,h,s=[cast(rr[key]) for key in ('ell','g','h','s')]
    k=1/g if odd else cast(rr['k'])
    src=k-ell+1
    W=mon(ell/2,2)+mon(cast(1)/2,0,2)
    w2=Poly(W)
    ar,ai,zr,zi=mon(1,1),mon(src,0,1),mon(-1,0,1),mon(2*k-src,1)
    S=[cast(0)]*n;V=S.copy();S[0]=-ell-1
    out=[]
    for m in range(3,n+1):
        j=m-2;Poly.degree=m
        R,Ri=mon(1)+mon(1,1),inverse_radius()
        tr,ur,nr=aux(W,ar,zr);ti,ui,ni=aux(W,ai,zi)
        ar+=integrate(Ri+(ti+R*nr.dx())*g,-zr*Ri+(ui+R*nr.dy())*g,m-1)
        ai+=integrate(-mon(src,0,1)*Ri-tr+R*ni.dx()*g,-zi*Ri+src-ur+R*ni.dy()*g,m-1)
        zr+=(-ar.dx()-nr*g).hom(j).int_y()
        zi+=(-ai.dx()-ni*g).hom(j).int_y()
        def closure():
            tr,ur,nr=aux(W,ar,zr);ti,ui,ni=aux(W,ai,zi)
            real=(tr.dy()-ur.dx()-zi.dx()*Ri+zi*Ri*Ri+ni.dy()*g+Ri*src).hom(j)
            imag=((ti.dy()-ui.dx()-nr.dy())*g+zr.dx()*Ri-zr*Ri*Ri).hom(j)
            return real,imag
        re,im=closure()
        def at(f,y):return f.get((j-y,y),cast(0))
        top=Poly()
        for (a,b),v in im.items():
            assert odd or b%2==1
            top+=mon(-v/(4*(a+1)*(b+1)*g*k),a+1,b+1)
        wh=mon(-cast(m-1)/(8*k),m-2,2)
        diff=lambda u:(u.dx().dx()-u.dy().dy())*2
        lap=lambda u:u.dx().dx()+u.dy().dy()
        rh=diff(wh)-mon(m-1,j)
        gh=lap(wh)
        re+=diff(top)
        q,r=W.dx(),W.dy()
        slope=(q*q+r*r)*g
        gs=(lap(top)-Ri*q+compose(S,W)*(1+slope)+compose(V,W)*(R*R-1-slope)).hom(j)
        if odd:
            wo=mon(-cast(1)/4,m-1,1)
            go=lap(wo)
            co=diff(wo)+mon((m-1)*j,m-3,1)
            J=cast(rr['j']) if m==3 else -at(re,1)/at(co,1)
            top+=wo*J
            re+=co*J
            gs+=go*J
            zr+=mon(J,m-1)
        pc=mon(2,1) if m%2 else mon(1)
        for _ in range(j//2):pc*=w2
        if m==3:
            H=h
            fresh=(at(re-2*gs,0)+H*at(rh-2*gh,0))/(2*at(pc,0))
        elif m==4:
            fresh=s
            H=-(at(re+2*gs,2)+2*fresh*at(pc,2))/at(rh+2*gh,2)
        else:
            H=-at(re,2)/at(rh,2)
            y=j-j%2
            if m%2:fresh=-(at(gs,y)+H*at(gh,y))/at(pc,y)
            else:fresh=-(at(re+2*gs,y)+H*at(rh+2*gh,y))/(2*at(pc,y))
        top+=wh*H
        zi+=mon(H,m-1)
        gs+=gh*H+pc*fresh
        re+=rh*H
        (V if m%2 else S)[j//2]=fresh
        top+=mon(-at(gs,0)/(m*(m-1)),m)
        re+=mon(-2*at(gs,0),j)
        gs+=mon(-at(gs,0),j)
        if m%2==0 or odd:
            top+=mon(-at(gs,j)/(m*(m-1)),0,m)
            re+=mon(2*at(gs,j),0,j)
            gs+=mon(-at(gs,j),0,j)
        W+=top
        if check:
            cr,ci=closure()
            assert not ci and not (cr-re)
            qr,rz=W.dx(),W.dy()
            angle=(qr*qr+rz*rz)*g
            assert not ((lap(W)-Ri*qr+compose(S,W)*(1+angle)+compose(V,W)*(R*R-1-angle)).hom(j)-gs)
        for typ,res in [('real',re),('gs',gs)]:
            for (_,y),v in sorted(res.items()):
                assert odd or y%2==0
                out.append((m,typ,y,v.f))
    return names,out,(W,ar,ai,zr,zi,S,V)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('n',type=int)
    ap.add_argument('--prime',type=int,default=0)
    ap.add_argument('--fixed',default='')
    ap.add_argument('--low',type=int,default=4)
    ap.add_argument('--odd',action='store_true')
    ap.add_argument('--solve',action='store_true')
    ap.add_argument('--timeout',type=int,default=40)
    a=ap.parse_args()
    fixed={k:Q(v) for k,v in (s.split('=') for s in a.fixed.split(',') if s)}
    names,rows,_=build(a.n,a.prime,fixed,odd=a.odd)
    print('names',names,flush=True)
    for m,t,y,f in rows:
        print(m,t,y,'degree',f.total_degree(),'terms',len(f),flush=True)
        if m<=a.low:print(f.factor(),flush=True)
    if a.solve:
        from qslib import singular
        ctx=rows[0][-1].context()
        guard=ctx.constant(1)
        for k in ('ell','g','k'):
            if k in names:guard*=ctx.gen(names.index(k))
        code=singular.ring(a.prime,names)+'\n'+singular.ideal([f for _,_,_,f in rows],char=a.prime)+'\nideal G=std(I);\n'
        code+=singular.emit('remainder','reduce(('+singular.poly(guard)+')^10,G)')+'\n'
        rr=singular.run(code,timeout=a.timeout,max_rss_gb=1.35)
        if not rr.ok or rr.values.get('remainder')!='0':
            print('UNFINISHED',rr.summary(),flush=True);raise SystemExit(3)
        print(rr.values)
    print('PASS')
