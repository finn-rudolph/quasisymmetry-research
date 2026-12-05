"""Complete zero-of-curvature residue calculation. Regenerate with --build."""
import argparse
from fractions import Fraction
from hashlib import sha256

import sympy as sp

from euler_rows import SCRATCH, build
from faces import X,Y,Z,a,b,c,nu,face,support
from reduced_faces import data,reduced_face,store_rows
from zero_face import top_rows

J,I2,b11,b02,b20,pp,K,U = sp.symbols("J I2 b11 b02 b20 pp K U")
unit = sp.S.One


class Region:
    """Relative interior of conv(vertices)+cone(rays), checked by affine inequalities."""
    def __init__(self,vertices,rays):
        self.vertices = vertices
        self.rays = rays

    def map(self,fn):
        origin = fn(*([0]*len(self.vertices[0])))
        return Region([fn(*p) for p in self.vertices],
                      [tuple(x-y for x,y in zip(fn(*p),origin)) for p in self.rays])

    def sample(self):
        return tuple(Fraction(sum(col),len(col))+sum(ray[j] for ray in self.rays)
                     for j,col in enumerate(zip(*self.vertices)))

    def check(self,points,top,side="zero"):
        """The extreme inequalities verify every support point over the entire region."""
        t = top[0]
        want = set(top)
        sign = 1 if side=="zero" else -1
        for w in points:
            dif = [sign*(p-q) for p,q in zip(w,t)]
            def dot(v):
                return sum(a*b for a,b in zip(dif[1:],v))
            d = [dif[0]+dot(v) for v in self.vertices]+[dot(v) for v in self.rays]
            assert min(d)>=0 and (max(d)==0)==(w in want),(w,t,d,self.vertices,self.rays)


def simple(chart,nm,region,sub,side="zero"):
    rows = support(chart,3)
    top,p = face(rows,nm,side,region.sample())
    region.check(rows[nm],top,side)
    return sp.factor(p.subs(sub,simultaneous=True))


def core(nm,region,exps,amps,cut=False,side="zero"):
    top,p = reduced_face(nm,side,region.sample(),exps,amps,cut=cut)
    region.check(data(cut)[nm],top,side)
    return p


def modj(p):
    n,d = sp.fraction(sp.cancel(p))
    return sp.factor(sp.rem(n,J**2+1,J)/d)


def same(p,v):
    assert modj(p-v)==0,(p,v)


def main():
    # A chart with a nonzero leading amplitude is used whenever a leading monomial is divided away.
    def raw(nm,verts,rays,sub=None,chart="eliminated"):
        region=Region(verts,rays).map(lambda a,b:(a,b,0))
        return simple(chart,nm,region,sub or {})
    # a=ord_k x, b=ord_k l. First decide all unequal fast cases.
    same(raw("Q2",[(-2,-2)],[(-1,-1),(0,1)]), X**6*nu**4/6)
    same(raw("Q2",[(-2,-2)],[(-1,-1),(0,-1)]), 2*X**2*Y**4*a**2*nu**4*(a+b+2)*(2*a+3*b+2)/3)
    same(raw("Q2",[(-2,-2)],[(0,-1),(1,0)]), 8*Y**4*b*nu**4*(3*b-2)/3)
    same(raw("Q2",[(-2,-2)],[(0,-1)],{a:-2}), 8*Y**4*b*nu**4*(3*b-2)*(X**2+1)/3)
    print("Unequal exponents beyond the bounded square: only a=-2, b<-2, X^2=-1 remains.")
    # a=b<-2. Nominal top is homogeneous in X,Y; divide by Y by setting X=T,Y=1.
    T=sp.Symbol("T")
    polys=[]
    for nm,d in [("Q2",6),("C32",8)]:
        p=raw(nm,[(-2,-2)],[(-1,-1)],{b:a})
        assert sp.Poly(p,X,Y).is_homogeneous and sp.Poly(p,X,Y).total_degree()==d
        cof=sp.cancel(p.subs({X:T,Y:1,nu:1})/(T**2*(T-a)**2))
        assert sp.denom(cof).is_Integer
        polys.append(cof)
    res=sp.factor(sp.resultant(*polys,T))
    same(res,(a+1)**3*(5*a+2)**2*(9*a+8)*(31*a+26)**2/2592)
    print("a=b<-2 angular resultant",res,"so X=aY")
    # Spin is forced down to exactly the speed scale and is isotropic there.
    mid=Region([(-2,-2)],[(-1,-2),(-1,-1)]).map(lambda a,c:(a,a,c))
    p=simple("spin","Q2",mid,{b:a,X:a*Y})
    same(p,-4*Z**2*Y**2*nu**4*(a+4*c)*(a-c+1)/3)
    tie=Region([(-2,)],[(-1,)]).map(lambda a:(a,a,a))
    p=simple("spin","Q2",tie,{b:a,c:a,X:a*Y})
    same(p,-20*a*Y**2*nu**4*(Z**2+(a+1)**2*Y**2)/3)
    print("a=b<-2: (tau-I2)/nu has order a, residue squared = -(a+1)^2 Y^2.")
    # Family A. Shift by J and use the large quadrupole R and F=qR.
    def Arow(nm,reg,ce=c,cut=False):
        return core(nm,reg.map(lambda a,c:(a,a,a+c,a)),(a,a,a+ce,a),
                    (a*Y,2*(a+1)*Y,2*(a+1)*Y*Z,Y),cut)
    low=Region([(-2,-2),(-2,2)],[(-1,-1),(-1,1)])
    linear=-4*Y**3*Z*nu**4*(a+1)*(3*a+2*c)*(a-c+2)/3
    same(Arow("Q2",low),linear)
    pc=Arow("C32",low)
    same(pc.subs(c,a+2),2*J*Y**4*Z*nu**5*(a+1)*(3*a+2)*(3*a**2-8*a-4))
    # At c=-a both active lower constants appear only in K=b11+J I2^2/3.
    edge=Region([(-2,2)],[(-1,1)])
    Q=Arow("Q2",edge,-a)/(Y**2*nu**2)
    C=Arow("C32",edge,-a)/(Y**3*nu**3)
    cond=[modj(p.subs({Z:U/(Y*nu**2),b11:K-J*I2**2/3})) for p in (Q,C)]
    assert all(p.free_symbols<={a,J,U,K} for p in cond)
    mat=sp.Matrix(cond).jacobian([K,U])
    assert sp.Matrix(cond)==(mat*sp.Matrix([K,U])).applyfunc(sp.factor) or all(
        sp.expand(t)==0 for t in sp.Matrix(cond)-mat*sp.Matrix([K,U]))
    same(mat.det(),56*a**3*(a+1)**2*(3*a+2))
    print("A, c=-a: determinant",modj(mat.det()),"; U=0, K=0. A nonzero residue is excluded.")
    # The same edge at U=0 handles c>-a, including q identically zero.
    mid=Region([(-2,2),(-2,4)],[(-1,1)])
    same(Arow("Q2",mid,cut=True),linear)
    pc=Arow("C32",mid,cut=True)
    same(pc.subs(c,-3*a/2),9*J*Y**4*Z*a**2*nu**5*(a+1)*(13*a+8)/4)
    end=Region([(-2,4)],[(-1,1)])
    cond=[]
    for nm,scale in [("Q2",Y**2*nu**2),("C32",Y**3*nu**3),("W",Y**4*nu**4)]:
        p=Arow(nm,end,2-a,True)/scale
        p=modj(p.subs({b02:(K+4*b20+pp)/2,Z:U/(Y*nu**2)}))
        assert p.free_symbols<={a,J,U,K}
        cond.append(p)
    mat=sp.Matrix([[sp.diff(p,K),sp.diff(p,U),p.subs({K:0,U:0})] for p in cond])
    assert all(sp.expand(v)==0 for v in sp.Matrix(cond)-mat*sp.Matrix([K,U,1]))
    cubic=185*a**3+378*a**2+216*a+32
    same(mat.det(),J*a**4*(a+1)**2*(a+2)*cubic/2)
    t=sp.Symbol("t")
    assert all(v<0 for v in sp.Poly(cubic.subs(a,-2-t),t).all_coeffs())
    print("A, c>=2-a: augmented determinant",modj(mat.det()),"; cubic has no root below -2.")
    # Family B. If the small slope is unbounded, it has -2<a<0.
    slow=raw("Q2",[(-2,-2),(0,-2)],[(0,-1)],chart="shift-eliminated")
    same(slow,-4*J*X*Y**4*a*nu**4*(a+3*b)*(a+2*b+2)/3)
    # Small slope now bounded. Use order 0 as an upper growth bound, even at residue 0.
    def Brow(nm,reg,ce=c):
        return core(nm,reg.map(lambda b,c:(0,b,b+c,b)),(0,b,b+ce,b),(X,2*Y,2*Y*Z,Y))
    mid=Region([(-2,-2),(-2,4)],[(-1,-1),(-1,1)])
    same(Brow("Q2",mid),8*Y**3*Z*nu**4*(b+c)*(2*b+c-2)/3)
    same(Brow("C32",mid).subs(c,-b),4*J*Y**4*Z*b**2*nu**5*(b+2))
    edge=Region([(-2,4)],[(-1,1)])
    Q=Brow("Q2",edge,2-b)
    same(Q,2*Y**2*b*nu**2*(8*Y*Z*nu**2+1)/3)
    C=Brow("C32",edge,2-b)
    same(C.subs(Z,-1/(8*Y*nu**2)),-J*Y**3*nu**3*b*(b+1)*(b+2)/2)
    print("B excluded for every small-slope order and every q order, including zero q.")
    # Two independent direct calculations of the normalized finite residue system.
    X0,S=sp.symbols("X S")
    poly=top_rows(3)
    for nm in ("Q2","C32","Q3"):
        p=raw(nm,[(-2,-2)],[],{a:-2,b:-2,Y:S})
        p=sp.factor(p/nu**{"Q2":4,"C32":5,"Q3":6}[nm])
        expect=sp.sympify(str(poly[nm]).replace("^","**"),locals={"X":X0,"S":S})
        same(p,expect)
    H=(X0**2+1)*((X0+2*S)**2+1)
    polys=[sp.cancel(sp.sympify(str(v).replace("^","**"),locals={"S":S})/H) for v in poly.values()]
    gb=sp.groebner(polys,S,X0)
    assert gb.reduce((X0**2+1)**3)[1]==0
    print("Bounded residues: (X^2+1)((X+2S)^2+1)=0, certified; direct graded and full Euler rows agree.")
    print("ZERO_TABLE_CERTIFIED")


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--build",action="store_true")
    opts=parser.parse_args()
    if opts.build:
        for ch in ("eliminated","spin","shift-eliminated"):
            build(ch,3)
        store_rows()
        store_rows(True)
    for name in ("eliminated_3","spin_3","shift-eliminated_3","reduced_3","reduced_3_cut"):
        path=SCRATCH/(name+".json")
        print(name,sha256(path.read_bytes()).hexdigest(),flush=True)
    main()
