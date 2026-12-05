"""Necessary conditions at k=infinity, with exact checks over whole exponent regions."""
import argparse
from hashlib import sha256

import sympy as sp

from euler_rows import SCRATCH, build
from faces import X,Y,Z,a,b,c,nu,face,support
from reduced_faces import store_rows
from spin_faces import build as converted
from zero_table import Region,core,modj,same,J,K,U,b02,b11,b20,pp

t,r = sp.symbols("t r")


def row(chart,nm,reg,sub):
    rows = support(chart,3)
    top,p = face(rows,nm,"pole",reg.sample(),sub=sub)
    reg.check(rows[nm],top,"pole")
    return p


def moving_tilt():
    def raw(nm,rays,sub):
        reg=Region([(0,0)],rays).map(lambda a,b:(a,b,0))
        return row("eliminated",nm,reg,sub)
    same(raw("Q2",[(1,1),(0,-1)],{}),X**6*nu**4/6)
    same(raw("Q2",[(1,1),(0,1)],{}),2*X**2*Y**4*a**2*nu**4*(a+b+2)*(2*a+3*b+2)/3)
    co=[]
    for nm,degree in [("Q2",6),("C32",8)]:
        p=raw(nm,[(1,1)],{b:a})
        assert sp.Poly(p,X,Y).is_homogeneous and sp.Poly(p,X,Y).total_degree()==degree
        f=sp.cancel(p.subs({X:t,Y:1,nu:1})/(t**2*(t-a)**2))
        assert sp.denom(f).is_Integer
        co.append(f)
    same(sp.resultant(*co,t),(a+1)**3*(5*a+2)**2*(9*a+8)*(31*a+26)**2/2592)
    reg=Region([(0,1),(0,2),(1,1)],[(1,1),(1,2)]).map(lambda a,c:(a,a,c))
    same(row("spin","Q2",reg,{b:a,X:a*Y}),-4*Z**2*Y**2*nu**4*(a+4*c)*(a-c+1)/3)
    line=Region([(0,)],[(1,)]).map(lambda a:(a,a,a+1))
    p=row("converted","C32i",line,{b:a,c:a+1,X:a*Y})
    same(p,Z**6*Y**2*a*nu**5*(18*a+13)/2)
    print("Unbounded tilt: b=a, X=aY, z=O(k^max(a,1)).",flush=True)
    line=Region([(1,)],[(1,)]).map(lambda a:(a,a,a))
    same(row("spin","Q2",line,{b:a,c:a,X:a*Y}),-20*a*Y**2*nu**4*(Z**2+(a+1)**2*Y**2)/3)
    reg=Region([(1,1)],[(1,1),(1,-1)])
    def small(nm,region,ce):
        return core(nm,region.map(lambda a,c:(a,a,a+c,a)),(a,a,a+ce,a),
                    (a*Y,2*(a+1)*Y,2*(a+1)*Y*Z,Y),side="pole")
    same(small("Q2",reg,c),-4*Y**3*Z*nu**4*(a+1)*(3*a+2*c)*(a-c+2)/3)
    edge=Region([(1,1)],[(1,-1)])
    cond=[]
    for nm,scale in [("Q2",Y**2*nu**2),("C32",Y**3*nu**3),("Wp",Y**4*nu**4)]:
        where=Region([(2,0)],[(1,-1)]) if nm=="Wp" else edge
        p=small(nm,where,2-a)/scale
        cond.append(modj(p.subs({b02:(K+4*b20+pp)/2,Z:U/(Y*nu**2)})))
    m=sp.Matrix([[sp.diff(p,K),sp.diff(p,U),p.subs({K:0,U:0})] for p in cond])
    assert all(sp.expand(v)==0 for v in sp.Matrix(cond)-m*sp.Matrix([K,U,1]))
    same(m.det(),J*a**4*(a+1)**2*(a+2)*(185*a**3+378*a**2+216*a+32)/2)
    k0=2+4/a
    same(cond[0].subs({K:k0,U:0}),0)
    same(cond[0].diff(K),a**2/3)
    same(cond[1].subs({K:k0,U:0}),-J*(10*a**3+42*a**2+48*a+16)/8)
    mid=Region([(1,1),(2,0)],[])
    p=small("H",mid,2-a).subs({b02:(K+4*b20+pp)/2,Z:U/(Y*nu**2)})
    c03,c21=sp.symbols("c03 c21")
    same(p,-3*U*Y**3*a**3*(a+1)*(5*K*b11+12*b11*b20+6*b11*pp-4*c03+4*c21)/2)
    print("Unbounded tilt: a>2 excluded. For 1<a<=2 the small quadrupole has exact order 2-a.")
    print("For 1<a<2 a further profile relation is necessary.",flush=True)
    one=Region([(1,1,2,1)],[])
    def tied(nm):
        p=core(nm,one,(1,1,2,1),(Y,t*Y,t*(4-t)*Y**2,Y),side="pole")
        return modj(p.subs(b02,(K+4*b20+pp)/2))
    same(tied("Q2"),Y**2*nu**2*(K+20*Y**2*nu**2*t*(t-4)-6)/3)
    same(tied("C32"),-J*Y**3*nu**3*(2*K*t-17*K+72*Y**2*nu**2*t**3-692*Y**2*nu**2*t**2+
          1616*Y**2*nu**2*t+46*t-14)/8)
    print("Two residue equations on a=b=1 verified.",flush=True)


def bounded():
    origin=Region([(0,0,0)],[])
    sub={a:0,b:0}
    p=row("eliminated","Q2",origin,sub)
    sat=[X**2-22*X*Y+16*Y**2+4,13*X*Y-2,7*X**3+6*X**2*Y+180*X*Y**2+4*X+64*Y**3-8*Y]
    same(p,nu**4*(X**2+1)**2*sat[0]/6)
    edge=Region([(0,0,2)],[])
    sub.update({c:2,Z:-(1+X**2)/2})
    same(row("converted","C32i",edge,sub),nu**5*(X**2+1)**6*sat[1]/64)
    same(row("converted","C32r",edge,sub),-nu**5*(X**2+1)**5*sat[2]/128)
    for nm in ("C32","Q3"):
        p=row("eliminated",nm,origin,{a:0,b:0,nu:1})
        cofactor=sp.cancel(p/(X**2+1)**2)
        assert sp.denom(cofactor).is_Integer
        sat.append(cofactor)
    assert list(sp.groebner(sat,X,Y))==[1]
    edge=Region([(0,0,1),(0,0,2)],[])
    sub={a:0,b:0,X:sp.I}
    same(row("spin","Q2",edge,sub),2*Z**2*nu**4*(4*Y*c+sp.I)*(2*Y*c-2*Y-3*sp.I)/3)
    same(row("converted","C32i",edge,sub),sp.I*Z**6*nu**5*(13*Y*c+4*sp.I)/2)
    edge=Region([(0,0,1)],[])
    same(row("spin","Q2",edge,{**sub,c:1}),-nu**2*(2*sp.I*Y+2*b02-2*sp.I*b11-2*b20-1+
                                                   (8*sp.I*Y-2)*nu**2*Z**2))
    sub.update({Y:sp.I*r,b02:b20+sp.I*b11+sp.Rational(1,2)+r+(1+4*r)*nu**2*Z**2,c:1})
    same(row("converted","C32i",edge,sub),-Z**4*nu**3*(r+1)*(2*nu**2*Z**2-9*r-4)/4)
    sub.pop(c)
    sub[b02]=b20+sp.I*b11+sp.Rational(1,2)+r
    mid=Region([(0,0,0),(0,0,1)],[])
    same(row("converted","C32i",mid,sub),-Z**4*nu**3*(c**2*r**2-2*c*r**2-c*r-8*r**2-12*r-4)/4)
    print("Bounded tilt and speed: X^2=-1, z=O(k); linear and sublinear spin residue conditions verified.",flush=True)


def fast_speed():
    def bc(verts,rays):
        return Region(verts,rays).map(lambda b,c:(0,b,c))
    reg=bc([(0,1),(0,2),(1,1)],[(1,1)])
    p=row("spin","Q2",reg,{a:0})
    same(p,8*Y**2*Z**2*nu**4*c*(b+2*c-2)/3)
    reg=bc([(0,1),(1,1)],[])
    same(row("spin","Q2",reg,{a:0,c:1}),2*Y**2*b*nu**2*(4*Z**2*nu**2+1)/3)
    same(row("converted","C32i",reg,{a:0,c:1}),-3*Y**2*Z**4*nu**3*(b+3)/4)
    reg=bc([(1,1)],[(1,1)])
    same(row("spin","Q2",reg,{a:0,c:b}),8*Y**2*b*nu**4*(Y**2+Z**2)*(3*b-2)/3)
    def small(nm,reg,ce):
        return core(nm,reg.map(lambda b,c:(0,b,b+c,b)),(0,b,b+ce,b),(X,2*Y,2*Y*Z,Y),side="pole")
    reg=Region([(1,1)],[(1,1),(1,-1)])
    same(small("Q2",reg,c),8*Y**3*Z*nu**4*(b+c)*(2*b+c-2)/3)
    reg=Region([(1,1)],[(1,-1)])
    same(small("Q2",reg,2-b),2*Y**2*b*nu**2*(8*Y*Z*nu**2+1)/3)
    same(small("C32",reg,2-b).subs(Z,-1/(8*Y*nu**2)),-J*Y**3*nu**3*b*(b+1)*(b+2)/2)
    edge=bc([(1,1)],[])
    sub={a:0,b:1,c:1}
    same(row("spin","Q2",edge,sub),2*Y**2*nu**2*(4*nu**2*(Y**2+Z**2)+1)/3)
    # Dimensionless A=(nu*Y)^2, B=(nu*Z)^2. Remove nonzero prefactors only in the case Z != 0.
    A,B=sp.symbols("A B")
    re=12*A**2+8*A*B+A-4*B**2+5*B
    im=4*A**3-8*A**2*B+A**2-12*A*B**2+3*A*B-2*B**2
    amps={A:(nu*Y)**2,B:(nu*Z)**2}
    same(row("converted","C32r",edge,sub),-3*Y**3*Z*nu*re.subs(amps)/2)
    same(row("converted","C32i",edge,sub),3*Y**2*im.subs(amps)/(2*nu))
    assert list(sp.groebner([4*(A+B)+1,re,im],A,B))==[1]
    reg=bc([(1,0),(1,1)],[])
    p=row("converted","C32r",reg,{a:0,b:1})
    same(sp.rem(p,Y**2+1/(4*nu**2),Y),sp.rem(Y**5*Z*nu**3*c*(c+2)*(c+3)/4,Y**2+1/(4*nu**2),Y))
    print("Bounded tilt, unbounded speed: b=1, 4*nu^2*Y^2=-1, spin is bounded.",flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--build",action="store_true")
    if parser.parse_args().build:
        for chart in ("eliminated","spin"):
            build(chart,3)
        store_rows()
        converted()
    for name in ("eliminated_3","spin_3","reduced_3","converted_3"):
        print(name,sha256((SCRATCH/(name+".json")).read_bytes()).hexdigest(),flush=True)
    moving_tilt()
    bounded()
    fast_speed()
    print("POLE_BOUNDS_CERTIFIED")
