"""Meridional strain recursion at a circular axis. No division by the angular exponent.
The curl-curl compatibility tensor is computed in an orthonormal cylindrical frame.
"""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'X79'/'axis'))
from design import Poly,mon,inverse_radius,compose
from higher import setup

def inv1(p,n):
    # p has constant coefficient 1.
    h=1-p
    v=mon(1)
    for _ in range(n):
        v=mon(1)+h*v
    return v

def goursat(n,cast,g,ss,vv):
    Poly.scalar=staticmethod(cast); Poly.degree=n
    x,y=mon(1,1),mon(1,0,1)
    Ri=inverse_radius()
    W=(x*x+y*y)*cast(Q(1,2))
    for d in range(3,n+1):
        q,r=W.dx(),W.dy()
        grad=(q*q+r*r)*g
        force=(Ri*q-compose(ss,W)*(1+grad)-compose(vv,W)*(2*x+x*x-grad)).hom(d-2)
        # Solve Poisson with zero radial Cauchy coefficient then correct the harmonic.
        top=Poly()
        for j in range(0,d-1,2):
            i=d-2-j
            value=(force.get((i,j),cast(0))-(i+2)*(i+1)*top.get((i+2,j),cast(0)))/((j+2)*(j+1))
            top+=mon(value,i,j+2)
        from math import comb
        const=-sum(v*(-1)**(j//2) for (_,j),v in top.items())/2**(d-1)
        for j in range(0,d+1,2):
            top+=mon(const*((-1)**(j//2)*comb(d,j)),d-j,j)
        assert not sum(v*(-1)**(j//2) for (_,j),v in top.items())
        assert not (top.dx().dx()+top.dy().dy()-force)
        W+=top
    return W

def strain_rows(W,u,w,g,l):
    q,t=W.dx(),W.dy()
    v=(-(1+t*t*g)*u+2*q*t*w*g)*inv1(1+q*q*g,Poly.degree//2)
    Y=-u-v
    X=-t*u+q*w
    Z=-t*w+q*v
    Ri=inverse_radius()
    R2i=Ri*Ri
    ux,uy=u.dx(),u.dy()
    wx,wy=w.dx(),w.dy()
    vx=v.dx()
    Yx,Yy=Y.dx(),Y.dy()
    Xx,Xy=X.dx(),X.dy()
    Zx,Zy=Z.dx(),Z.dy()
    # Order: zz,Rz,RR,Rphi,phiz,phiphi. The one-phi rows are divided by d.
    return [
        Yx.dx()+Ri*(-ux+2*Yx-2*Xx*g*l)+R2i*(u*l*l-2*X*l)*g,
        -Yx.dy()+Ri*((Zx+Xy)*g*l+uy-Yy)+R2i*(Z*l-w*l*l)*g,
        Yy.dy()+Ri*(vx-2*wy-2*Zy*g*l)+R2i*v*g*l*l,
        Zx.dy()-Xy.dy()+Ri*(-vx*l+wy*l-Zy)+R2i*v*l,
        -Zx.dx()+Xx.dy()+Ri*(wx*l-Zx-uy*l+2*Xy)-R2i*(w*l-Z),
        vx.dx()-2*wx.dy()+uy.dy()
    ]

def solve(W,g,l,u0,w0,n,cast):
    u,w=mon(u0),mon(w0)
    defects=[]
    for j in range(1,n+1):
        Poly.degree=j+1
        rows=strain_rows(W.tr(j+2),u,w,g,l)
        ux,minus_uy,div=[h.hom(j-1) for h in rows[:3]]
        uj=(-minus_uy).int_y()+mon(ux.get((j-1,0),cast(0))/j,j)
        wj=(div-uj.dx()).int_y()*cast(Q(1,2))
        u+=uj
        w+=wj
        rows=strain_rows(W.tr(j+2),u,w,g,l)
        h=rows[3].get((j-1,0),cast(0))/j
        w+=mon(h,j)
        rows=strain_rows(W.tr(j+2),u,w,g,l)
        assert not rows[1].hom(j-1) and not rows[2].hom(j-1)
        assert not rows[0].get((j-1,0)) and not rows[3].get((j-1,0))
        for rr,row in enumerate(rows):
            d=j-2 if rr==5 else j-1
            for (_,b),co in sorted(row.hom(d).items()):
                if co:defects.append((j,rr,b,co))
    return defects

def straight(n,prime,chart):
    names=['g','l','ratio']+[('v' if d%2 else 's')+str((d-3)//2 if d%2 else (d-2)//2) for d in range(3,n+3)]
    cast,gens=setup(names,prime)
    g,l,ratio,*prof=gens
    ss=[cast(-2)]+list(prof[1::2])
    vv=list(prof[::2])
    W=goursat(n+2,cast,g,ss,vv)
    u0,w0=(cast(1),ratio) if chart=='u' else (ratio,cast(1))
    return names,solve(W,g,l,u0,w0,n,cast)

if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument('n',type=int)
    ap.add_argument('--prime',type=int,default=0)
    ap.add_argument('--chart',choices=['u','w'],default='u')
    a=ap.parse_args()
    names,rows=straight(a.n,a.prime,a.chart)
    print('variables',names)
    for j,r,b,co in rows:
        print('j,row,ypower',j,r,b,'size',len(co),'poly',co if j<=2 else str(co.degrees()))
