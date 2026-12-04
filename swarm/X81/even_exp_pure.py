"""Pure meridional polarizations of an arbitrary reflected nonzero angular exponent."""
import argparse
from fractions import Fraction as Q
from math import comb
from angular_pencil import Rat,simplify
from real_exponent import Poly,mon,setup,poisson,compose,inverse_radius,integrate,aux
from pure_resultant import norm,clean
from qslib import singular

def build(n,p,diag,especial=None):
    names=(['ell'] if especial is None else [])+['g','x','v']
    if not diag or especial==1:names.append('s')
    if diag and especial==Q(1,3):names.append('v1')
    raw,gens=setup(names,p);Rat.raw=staticmethod(raw);Rat.one=raw(1);cast=Rat.cast;Poly.scalar=staticmethod(cast);Poly.degree=n
    var=dict(zip(names,map(cast,gens)))
    g,X=var['g'],var['x'];ell=var['ell'] if especial is None else cast(especial)
    u=cast(int(diag));wi=1-u;rho=1/X;mu=rho-1
    B,K=(mu/g,g) if diag else (cast(1),mu)
    M=((ell-1)*u+B*wi)*X
    W=mon(ell/2,2)+mon(Q(1,2),0,2);w2=Poly(W)
    ar=mon(u*X)+mon(u,1);ai=mon(K*M,0,1);zr=mon(-u,0,1);zi=mon(2*wi-K*M,1)
    S=[cast(0)]*n;V=S.copy();S[0]=-ell-1
    out=[];units={}
    for m in range(3,n+1):
        j=m-2;Poly.degree=m
        R,Ri=mon(1)+mon(1,1),inverse_radius()
        tr,ur,nr=aux(W,ar,zr);ti,ui,ni=aux(W,ai,zi)
        ar+=simplify(integrate(ar*Ri*rho-ti*(g*B)+R*nr.dx()*g,zr*Ri*mu-ui*(g*B)+R*nr.dy()*g,m-1))
        ai+=simplify(integrate(ai*Ri*rho-tr*K+R*ni.dx()*g,(zi*mu+K*M)*Ri-ur*K+R*ni.dy()*g,m-1))
        zr+=simplify((-ar.dx()-nr*g).hom(j).int_y());zi+=simplify((-ai.dx()-ni*g).hom(j).int_y())
        def curl():
            tr,ur,nr=aux(W,ar,zr);ti,ui,ni=aux(W,ai,zi)
            re=(tr.dy()-ur.dx()+ur*Ri*rho-ni.dy()*(g*B)+zi.dx()*Ri*B-(zi*B+M)*Ri*Ri*(1+rho)).hom(j)
            im=(ti.dy()-ui.dx()+ui*Ri*rho-nr.dy()*K+zr.dx()*Ri*(K/g)-zr*Ri*Ri*((K/g)*(1+rho))).hom(j)
            return simplify(re),simplify(im)
        re,im=curl()
        def at(F,y):return F.get((j-y,y),cast(0))
        H=(-at(im,1)/((m-1)*j) if diag else -at(re,0)/(m-1)).reduce()
        zi+=mon(H,m-1);re+=mon(H*B*(m-1),j)
        im+=mon(H*((m-1)*j),j-1,1)
        q,r=W.dx(),W.dy();sq=(q*q+r*r)*g
        rhs=(Ri*q-compose(S,W)*(1+sq)-compose(V,W)*(R*R-1-sq)).hom(j)
        pc=mon(2,1) if m%2 else mon(1)
        for _ in range(j//2):pc*=w2
        def act(w):return (w.dx().dx()-w.dy().dy())*2
        def lap(w):return w.dx().dx()+w.dy().dy()
        if diag:
            top=simplify(poisson(m,rhs))
            base=simplify(lap(re+act(top)));co=simplify(-act(pc))
            if m==3:fresh=var['v']
            elif co:
                key,z=next(iter(sorted(co.items(),reverse=True)))
                if not z.n.is_constant():
                    for f,_ in z.n.factor()[1]:units[str(f)]=f
                fresh=(-base.get(key,cast(0))/z).reduce()
            else:fresh=var[{4:'s',5:'v1'}[m]]
            top+=simplify(poisson(m,-pc)*fresh)
            re+=act(top)
            fx=(-at(re,0)/(4*m*(m-1))).reduce()
            harm=Poly()
            for y in range(0,m+1,2):harm+=mon(fx*((-1)**(y//2)*comb(m,y)),m-y,y)
            top+=harm;re+=act(harm);gs=Poly()
        else:
            top=Poly()
            for (xx,y),z in im.items():
                assert y%2==1
                top+=mon(-z/(4*(xx+1)*(y+1)),xx+1,y+1)
            im=Poly();gs=simplify(lap(top)-rhs)
            if m==3:fresh=var['v']
            elif m==4:fresh=var['s']
            else:
                y=j-1 if m%2 else j-2
                co=at(pc,y)
                if not co.n.is_constant():
                    for ff,_ in co.n.factor()[1]:units[str(ff)]=ff
                fresh=(-at(gs,y)/co).reduce()
            gs+=pc*fresh
            top+=mon(-at(gs,0)/(m*(m-1)),m);gs+=mon(-at(gs,0),j)
            if m%2==0:
                top+=mon(-at(gs,j)/(m*(m-1)),0,m);gs+=mon(-at(gs,j),0,j)
        W=simplify(W+top);(V if m%2 else S)[j//2]=fresh
        re=simplify(re);im=simplify(im);gs=simplify(gs)
        a,b=curl();assert not (a-re) and not (b-im)
        q,r=W.dx(),W.dy();sq=(q*q+r*r)*g
        assert not ((lap(W)-Ri*q+compose(S,W)*(1+sq)+compose(V,W)*(R*R-1-sq)).hom(j)-gs)
        leftover=[('real',simplify(lap(re)) if diag else re),('imag',im),('gs',gs)]
        for label,F in leftover:
            for (_,y),z in sorted(F.items()):
                if z:out.append((m,label,y,norm(z.n,p)))
    return names,out,list(units.values())

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('polar',choices=['shear','diag']);ap.add_argument('--n',type=int,default=7)
    ap.add_argument('--prime',type=int,default=40009);ap.add_argument('--ell',type=Q);ap.add_argument('--solve',action='store_true')
    ap.add_argument('--timeout',type=int,default=40);a=ap.parse_args()
    nm,rows,ug=build(a.n,a.prime,a.polar=='diag',a.ell)
    ctx=rows[0][-1].context();z=dict(zip(nm,ctx.gens()))
    units=[z['g'],z['x'],z['x']-1,z['v']]+([z['ell']] if 'ell' in z else [])+ug
    fs=[clean(f,units,a.prime) for m,k,y,f in rows]
    print('inputs',nm,'pivots',[str(f) for f in ug],'rows',[(m,k,y,len(f),f.total_degree()) for (m,k,y,_),f in zip(rows,fs)],flush=True)
    if a.solve:
        guard=ctx.constant(1)
        for f in units:guard*=f
        code=singular.ring(a.prime,nm)+'\n'+singular.ideal(fs,char=a.prime)+'\nideal G=std(I);\n'
        code+=singular.emit('check','reduce(('+singular.poly(guard)+')^8,G)')
        rr=singular.run(code,timeout=a.timeout,max_rss_gb=1.35)
        if not rr.ok or rr.values['check']!='0':
            print('UNFINISHED',rr.summary(),flush=True);raise SystemExit(3)
        print(rr.values)
    print('PASS')
