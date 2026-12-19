"""Pure strength. Compatibility on unrestricted jets and the z derivative bound."""
import traceback
import sympy as sp


def check():
    w,x,y,I,X,Y,X2,Y2=sp.symbols('w x y I X Y X2 Y2')
    a,b,p=sp.symbols('a b p')
    r=x*x+y*y
    E=r+w/4
    tau=I+y
    def eq(expr):
        v=sp.cancel(expr)
        if v!=0:
            raise AssertionError(str(v))
    def diff(expr,f):
        return sum(expr.diff(z)*f[z] for z in f)
    d={w:2*w*x,x:X,y:Y,X:X2,Y:Y2}
    dw=-2*w*(Y+2*x*tau)
    dx=-diff(Y+2*x*tau,d)
    dy=diff(X+x*x-tau*tau+w/2,d)-2*a
    flow={w:dw,x:dx,y:dy,I:2*a}
    hs=-2*y/w
    hv=1-2*X/w-2*tau*hs
    eq(w*(diff(hv,d)-diff(hs,flow))-4*(diff(E,d)-a))
    J=y*X-x*Y-2*E*y+w*y/4
    eq(diff(E,flow)-2*diff(J,d)+2*I*a-2*(2*y-I)*(diff(E,d)-a))
    print("unrestricted D h_z - (D h)_z and energy derivative identities passed")

    L=sp.Symbol("L")
    u=a/(2*r)
    g=L-2*tau
    F=b/(2*r)-2*L*x-(g+I)*a/r+2*E*u*y/r
    pos={w:2*w*x,x:-w/4+L*y+u*x,y:-L*x+u*y,L:F,b:p}
    def D(z):
        return sp.cancel(diff(z,pos))
    sub={X:D(x),Y:D(y),X2:D(D(x)),Y2:D(D(y))}
    eq(D(E)-a)
    eq(J.subs(sub)-L*r+2*E*y)
    eq(2*D(L*r-2*E*y)-2*I*a-b)
    v={w:2*w*(g*x-u*y),x:D(g*x-u*y),y:D(g*y+u*x)-a,I:2*a,a:p}
    for key in [w,x,y]:eq(v[key]-flow[key].subs(sub))
    eq(diff(E,v)-b)
    print("affine energy and first order s,z systems agree on r != 0")
    L1=sp.Symbol("L1")
    v[L]=L1
    ex=D(v[x])-diff(pos[x],v)
    ey=D(v[y])-diff(pos[y],v)
    Ldot=(y*(D(v[x])+v[w]/4)-x*D(v[y])-L*(y*v[y]+x*v[x])-u*(y*v[x]-x*v[y]))/r
    eq(y*ex-x*ey-r*(Ldot-L1))
    eq(x*ex+y*ey)
    print("commuting derivatives determine L_z, coefficient r")
    cut={a:0,b:0,p:0}
    zeroD={z:f.subs(cut) for z,f in pos.items()}
    v[L]=sp.cancel(Ldot.subs(cut))
    for z in [I,w,x,y,L]:
        eq(v[z].subs(cut)-g*zeroD.get(z,0))
    eq(diff(g,zeroD))
    q=sp.Symbol("q")
    v[b]=q
    residual=(diff(F,v).subs(cut)-diff(v[L],zeroD))
    eq(residual-q/(2*r))
    print("D(L_z)=(D L)_z has coefficient 1/(2r) on E_zz and no constant forcing")
    print("PASS. Exact compatibility checks for the short-period argument.")


if __name__=="__main__":
    try:check()
    except Exception:
        traceback.print_exc()
        print("FAIL. Pure-strength identities incomplete.")
        raise SystemExit(3)
