"""Bounded-speed and bounded-spin pole residues, including the indicial spectrum."""
import sympy as sp
from flint import fmpq

from scaled import ScaledGeometry,coeff,orders,ring,solve_speed


def modj(p,J):
    n,d=sp.fraction(sp.cancel(p))
    return sp.factor(sp.rem(n,J**2+1,J)/d)


def check():
    r=ring(2);g=r.g
    f=solve_speed(r,2)
    g0=coeff(r,f,0)
    x,l,z,w,z2,nu,J=(g[s] for s in ("x","l0","z0","z1","z2","nu","J"))
    env=dict(g)
    env["x"]=J
    env["l0"]=J*l
    env["b02"]=g["b20"]+J*g["b11"]+fmpq(1,2)+l
    freeze=[env[s] for s in r.names]
    def at(p):return r.red(p.compose(*freeze))
    assert at(g0)==0 and at(g0.derivative(r.idx["l0"]))==3*J
    geo=ScaledGeometry(r,l,g["I2"]+nu*z)
    rows={}
    for m in range(2,6):
        rows.update(geo.level(m))
    assert rows["Q2"]==0
    assert all(orders(r,p)==[2] for name,p in rows.items() if name!="Q2")
    C=coeff(r,rows["C32"],2)
    slope=-nu**3/4
    assert C.derivative(r.idx["z2"])==slope
    G=r.red((C-slope*z2)*4*r.ni**3)
    assert at(G.derivative(r.idx["z1"]))==J*(1+2*l)
    assert at(G.derivative(r.idx["z0"]))==-4*(2*l+1)*(l+1)
    assert all(G.degrees()[r.idx[f"z{i}"]]<=0 for i in range(2,14))
    assert all(g0.degrees()[r.idx[f"z{i}"]]<=0 for i in range(14))
    print("Monic lower boundary system verified: tilt eigenvalue 2J, speed eigenvalue 3J.")
    print("Spin acceleration has derivatives J(1+2r) on spin velocity and -4(2r+1)(r+1) on spin.")
    for i in range(1,14):
        env[f"z{i}"]=env[f"l{i}"]=r.zero
    freeze=[env[s] for s in r.names]
    j,N,R,Z,c30,j2=sp.symbols("J nu r Z c30 j2")
    out={}
    for name,p in rows.items():
        if name!="Q2":
            val=sp.sympify(str(at(coeff(r,p,2))).replace("^","**")).subs({"ni":1/N,"l0":R,"z0":Z})
            out[name]=modj(val,j)
    piv=sp.Matrix([out["C32"],out["Q3"]]).jacobian([c30,j2])
    assert sp.factor(piv.det())==6*N**2
    solve=sp.solve([out["C32"],out["Q3"]],[c30,j2],dict=True)[0]
    for name,p in out.items():
        out[name]=modj(p.subs(solve,simultaneous=True),j)
        print("h^2",name,out[name])
    H=(R+1)**2*(2*R+1)
    assert sp.factor(out["C42"]+4*N**3*H/5)==0
    assert all(sp.denom(sp.cancel(p/H)).is_Integer for p in out.values())
    d=sp.Symbol("d")
    # t=1/k, dot(t)/t=-J*r. The full characteristic polynomial is block triangular.
    spin=-d**2*R**2-d*R*(1+2*R)+4*(2*R+1)*(R+1)
    for scale in (1,2):
        res=-sp.Rational(1,scale)
        roots=sp.factor((d*R+2)*(d*R+3)*spin)
        roots=sp.factor(roots.subs(R,res))
        print("indicial r =",res, roots)
    print("BOUNDED_RESIDUES_CERTIFIED")


if __name__=="__main__":
    check()
