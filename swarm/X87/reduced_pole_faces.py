"""Direct monomial valuations of the M23 reduced rows at the unbounded-tilt edges."""
from fractions import Fraction

import sympy as sp

from reduced_m23 import build


a,Y,n,J,K,U,t=sp.symbols("a Y nu J K U t")
b02,b20,b11,pp,c03,c21=sp.symbols("b02 b20 b11 pp c03 c21")


def normal(f):
    num,den=sp.fraction(sp.cancel(f))
    return sp.factor(sp.rem(num,J**2+1,J)/den)


def face(r,p,left,right,tied=False):
    # A monomial has k exponent offset + slope*a. Use both endpoints
    # (and the unbounded slope when needed) to certify the entire interval.
    sample=(Fraction(left)+right)/2 if right is not None else left+1
    z=U/(Y*n**2)
    r0=t*Y if tied else 2*(a+1)*Y
    f0=t*(4-t)*Y**2 if tied else r0*z
    amplitudes={s:sp.Symbol(s) for s in r.names}
    amplitudes.update(k=1,ki=1,ni=1/n,nu=n,Ri=1/r0,s=a*Y,
                       b02=(K+4*b20+pp)/2)
    grading={s:(0,0) for s in r.names}
    grading.update(k=(1,0),ki=(-1,0),s=(0,1),Ri=(0,-1))
    for j in range(7):
        grading[f"R{j}"]=(0,j+1)
        amplitudes[f"R{j}"]=r0*Y**j*a**j*sp.factorial(j)
    for j in range(3):
        grading[f"F{j}"]=(2,j)
        amplitudes[f"F{j}"]=f0*Y**j*sp.prod(2+i*a for i in range(j))
    groups={}
    for mon,c in p.to_dict().items():
        idx=[(r.names[i],int(v)) for i,v in enumerate(mon) if v]
        w=tuple(sum(grading[s][j]*i for s,i in idx) for j in (0,1))
        groups.setdefault(w,[]).append((str(c),idx))
    best=max(u+v*sample for u,v in groups)
    leaders=[w for w in groups if w[0]+w[1]*sample==best]
    for (u,v) in groups:
        h,m=leaders[0]
        assert (h-u)+(m-v)*left>=0
        assert ((h-u)+(m-v)*right>=0) if right is not None else (m>=v)
    if left!=right:
        assert len(leaders)==1
    pol=sum(sp.Rational(c)*sp.prod(amplitudes[s]**i for s,i in idx)
            for w in leaders for c,idx in groups[w])
    return normal(pol.subs(a,1) if tied else pol)


def check():
    r,rows=build()
    values=[normal(face(r,rows[nm],2,None)/(Y*n)**d)
            for nm,d in (("Q2",2),("C32",3),("Wp",4))]
    mat=sp.Matrix([[v.diff(K),v.diff(U),v.subs({K:0,U:0})] for v in values])
    assert all(normal(v)==0 for v in sp.Matrix(values)-mat*sp.Matrix([K,U,1]))
    det=normal(mat.det())
    assert normal(det-J*a**4*(a+1)**2*(a+2)*(185*a**3+378*a**2+216*a+32)/2)==0
    print("a>2 augmented determinant",det,flush=True)
    guard=5*K*b11+12*b11*b20+6*b11*pp-4*c03+4*c21
    h=face(r,rows["H"],1,2)
    assert normal(h+3*U*Y**3*a**3*(a+1)*guard/2)==0
    print("1<a<2 profile condition",guard,flush=True)
    q=face(r,rows["Q2"],1,1,True)
    c=face(r,rows["C32"],1,1,True)
    assert normal(q-Y**2*n**2*(K+20*Y**2*n**2*t*(t-4)-6)/3)==0
    assert normal(c+J*Y**3*n**3*(2*K*t-17*K+72*Y**2*n**2*t**3-692*Y**2*n**2*t**2+
                       1616*Y**2*n**2*t+46*t-14)/8)==0
    kres=6-20*Y**2*n**2*t*(t-4)
    elim=normal(-8*c.subs(K,kres)/(J*(Y*n)**3))
    assert normal(elim-(t-2)*(32*Y**2*n**2*t*(t-4)+58))==0
    print("a=1",elim,"= 0; either t=2 or K=169/4.")
    print("M23_UNBOUNDED_TILT_EDGE_CHECKED")


if __name__=="__main__":
    check()
