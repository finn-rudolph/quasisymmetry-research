"""Independent symbolic first correction, no imports from the lane.

Run with swarm/sw run X143 swarm/X143/review/rows.py.
Write Z=x+iy, H=x-iy. Divide each variation by exp(ikt)*Z**N.
Derivatives marked var=True include both factors, k=2-2*N.
"""
import sympy as s
from sympy import I, Matrix as vec, expand, simplify, symbols

Z,H,N,g,b = symbols("Z H N gamma gamma_plus")
x,y = (Z+H)/2,(Z-H)/(2*I)

def d(f,j,var=False):
    return f.diff(Z)*(1 if j == 0 else I) + f.diff(H)*(1 if j == 0 else -I) + (
        (1 if j == 0 else I)*N*f/Z if var else 0*f)

def time(f,var=False):
    return 2*I*(Z*f.diff(Z)-H*f.diff(H)+(f if var else 0*f))

def T(v,var=False):
    return time(v,var)+vec([-v[1],v[0],0])

def det(a,c,e):
    return a.dot(c.cross(e))

def wedge(v,w,first_var):
    return (d(v,0,first_var).dot(d(w,1,not first_var))
            -d(v,1,first_var).dot(d(w,0,not first_var)))

def main():
    R=vec([1,0,0])
    b0=T(R)
    U=vec([x,-y,y])
    U2=-R*Z*H/2+g*vec([1,-I/2,-I])*H**2+b*vec([1,I/2,I])*Z**2
    V=vec([1,I,I])
    B,B2,v=T(U),T(U2),T(V,True)
    # Derive the inhomogeneous gradient from BOTH components of
    # d p = X_tt . dX - d(|X_t|^2/2), with no radial contraction.
    grad = [expand(T(v,True).dot(d(U,j))+T(B).dot(d(V,j,True))
                   -d(B.dot(v),j,True)) for j in range(2)]
    gr0,gr1 = symbols("gr0 gr1")
    G=gr0*Z+gr1*H
    ans=s.solve([expand(d(G,j,True)-grad[j]) for j in range(2)],(gr0,gr1),dict=True)
    assert ans==[{gr0:0,gr1:2}]
    G=G.subs(ans[0])
    # Multilinear Jacobian in x,t,y and exterior derivative of the
    # tangential velocity one-form (its nonzero time modes vanish).
    u0,u1=d(U,0),d(U,1)
    v0,v1=d(V,0,True),d(V,1,True)
    J=expand(det(u0,v,u1)+det(v0,B,u1)+det(u0,B,v1)
             +det(v0,b0,d(U2,1))+det(d(U2,0),b0,v1))
    W=expand(wedge(V,B2,True)+wedge(U2,v,False))
    print("Force potential, volume source, wedge source after division")
    print(G, J, W, sep="\n")
    # Solve for the correction directly. The volume and wedge sources have
    # angular indices N,N-2. The resonant pressure has index N-1.
    # The planar combinations below omit the free pure powers.
    a,c,e,f,P=symbols("a c e f P")
    left=a*H+c*H**2/Z
    right=e*Z+f*H
    Vr=left+right
    h=expand(G-P*H-2*Vr)
    mean=h.coeff(H,1).coeff(Z,0)
    Vphi=(h.coeff(Z,1)*Z-h.coeff(H,2)*H**2)/(4*I)
    V1=vec([Vr,Vphi,I*(left-right)])
    div=expand(det(d(V1,0,True),b0,u1)+det(u0,b0,d(V1,1,True))+J)
    wed=expand(wedge(V1,B,True)+wedge(U,T(V1,True),False)+W)
    eq=[mean,div.coeff(H,0),div.coeff(H,1)*Z,wed.coeff(H,0),wed.coeff(H,1)*Z]
    sol,=s.solve(eq,[a,c,e,f,P],dict=True)
    for zero in [div,wed,h-time(Vphi,True)]:
        assert simplify(zero.subs(sol))==0
    assert simplify(sol[P]-4*N+16*g)==0
    F1=expand(2*(v.dot(B)+b0.dot(T(V1,True))).subs(sol))
    row=s.factor(F1.coeff(H,2)*Z)
    assert simplify(row-N*(N-1+12*g)/2)==0
    print("Resonant pressure:",sol[P])
    print("Fixed-label strength at N-3:",row)
    # Independent resonant input (degree L=N-1, time 0). Analyticity,
    # zero curl and div sources and force at leading order give
    # curl = -p_y/2, V_phi = 0 on time zero, and pure input left - p/8 = 1.
    L=N-1
    p0,d0,d1=symbols("p0 d0 d1")
    left=d0+d1*H/Z
    # The other combination equals p0/8 from div and curl.
    right=p0/8
    u=vec([left+right,0,I*(left-right)])
    def dl(q,j):
        return d(q,j,True).subs(N,L)
    da=dl(u[0],0)+dl(u[2],1)
    ca=dl(u[2],0)-dl(u[0],1)+dl(p0,1)/2
    sol0,=s.solve([da,ca,2*(d0+right)+p0,d0-p0/8-1],(p0,d0,d1),dict=True)
    F0=-2*sol0[d1]
    assert sol0[p0]==-s.Rational(4,3) and simplify(F0+L/3)==0
    print("Time zero input: leading pressure and strength at N-3:",sol0[p0],F0)
    # Solve both second harmonic rows modulo their residuals. Set upper
    # input to 1. Lower requires a1+L*a0=0 so the contour term at L-2
    # drops out. Output is modulo the upper row coefficient.
    A=3*(1+sol[P]/4)
    upper=s.simplify(sol[P]/2-2*L)
    lower=s.factor(L*(row+A*F0))
    print("h_(N-1)/r:",A,"upper:",upper)
    for n in [3,4]:
        value=expand(lower.subs(N,n))
        print("k =",2-2*n,"label =",n-3,"row =",value,"critical =",value.subs(g,s.Rational(1,4)))
    assert expand(lower.subs(N,3)+13*upper/2)==3
    assert expand(lower.subs(N,4)+27*upper/2)==0

if __name__=="__main__":
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        raise SystemExit(3)
