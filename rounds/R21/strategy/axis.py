"""Verify axis identities in the integer-transform continuation argument.

From the Euclidean derivatives of the harmonic potential chi, test Laplacian G,
the moving frame equations and the integrated transverse moment. No use of
the near-axis code of other lanes. Source of the proof is strategy.tex.
"""
import sys
import sympy as s


def check(name, f):
    residual = s.factor(s.cancel(f))
    if residual != 0:
        raise ArithmeticError(f"{name}: {residual}")
    print("PASS", name, flush=True)


def general_identity():
    # Symmetric jets up to order 5 in three variables.  Eliminate any pair
    # of z derivatives using Delta chi=0.  Keep the gradient completely free.
    from functools import cache

    @cache
    def jet(i,j,k):
        if k>=2:
            return -jet(i+2,j,k-2)-jet(i,j+2,k-2)
        return s.Symbol(f"c{i}{j}{k}")

    def D(f,index):
        total = 0
        for v in f.free_symbols:
            powers = list(map(int, v.name[1:]))
            powers[index] += 1
            total += s.diff(f,v)*jet(*powers)
        return total
    def grad(f):
        return s.Matrix([D(f,i) for i in range(3)])
    B = grad(jet(0,0,0))
    H = s.Matrix.hstack(*(grad(f) for f in B))
    V, T = (H**2).trace(), (H**3).trace()
    G = B.dot(grad(B.dot(B)))
    check("ambient Delta G", sum(D(D(G,i),i) for i in range(3))-4*(B.dot(grad(V))+T))


def moving_frame():
    # Indices 0=tangent, 1=Frenet normal, 2=binormal.  H = Hess chi, J=third jet.
    k, x, y, d, e, f, g = s.symbols("k x y dx dy ddx ddy", real=True)
    def D(F):
        return s.diff(F,k)*k*x+s.diff(F,x)*d+s.diff(F,y)*e+s.diff(F,d)*f+s.diff(F,e)*g
    omega=s.Matrix([[0,-k,0],[k,0,-y],[0,y,0]])
    along=lambda M: M.applyfunc(D)+omega*M-M*omega
    H=s.Matrix([[0,k,0],[k,-x,-y],[0,-y,x]])
    J0=along(H)
    A=H**2+J0 # Hess F/2
    for i in range(3):
        check(f"gradient G/2 component {i}",(H**2+A)[i,0])
    # Hess G/2 = k J1 + C.  Its vanishing determines J1.  Compare with
    # harmonicity of chi at degree one in the transverse variables.
    C=along(A)+H*A+A*H
    J1=-C/k
    for i in range(3):
        check(f"third jet symmetry 01{i}", J1[0,i]-J0[1,i])
    r=x*x+y*y
    W=k**2
    energy=r+W/4
    check("third jet trace", k*J1.trace()+4*D(energy))
    J2=s.Matrix([[J0[2,0],J0[2,1],J0[2,2]],
                 [J0[2,1],J1[2,1],J1[2,2]],
                 [J0[2,2],J1[2,2],-J0[2,0]-J1[2,1]]])
    V, T = (H**2).trace(), (H**3).trace()
    check("axis Delta G/4", D(V)+T-2*D(energy))
    V2=2*(H*J2).trace()
    T2=3*(H**2*J2).trace()
    check("binormal trace of cubic Hessian power", k*T2-3*D(D(W*y)))
    S=x*e-y*d+(energy+r)*y
    check("binormal trace of squared Hessian", k*V2+3*D(W*y)+4*D(S)-8*y*D(energy))
    b=s.Symbol("b")
    flow = {d:(2*y-b)*y-W/4, e:(b-2*y)*x}
    check("moving coefficient energy", D(energy).subs(flow))
    check("angular momentum", (S-r*b-W*y/2).subs(flow))
    check("moment derivative at fixed b", D(r*b+W*y/2).subs(flow))
    check("first integral", (D(2*W*y-b*W)).subs(flow))
    check("drift of x", (d-((2*W*y-b*W)*y/W-W/4)).subs(flow))
    # Second Jacobi field, using exactly the X62 variables on r>0.
    m, b1, b2 = s.symbols("m b1 b2")
    rules = {k:k*x,x:flow[d],y:flow[e],m:2*y/W,b:b1,b1:b2}
    def deriv(F):
        return sum(s.diff(F,var)*val for var,val in rules.items())
    def reduce(F):
        return s.cancel(F.subs({f:deriv(flow[d]),g:deriv(flow[e])}).subs(flow))
    moment = r*b+W*y/2
    Hmom = 2*energy**2-b*moment
    Tmom = Hmom/W - m*r*b1
    V1 = 2*(H*J1).trace()
    T1 = 3*(H**2*J1).trace()
    M=deriv(reduce(V1/k-m*k*V2))+2*deriv(V)+reduce(T1/k-m*k*T2)
    check("second transverse moment", M+4*deriv(Tmom))


if __name__=="__main__":
    try:
        print("SymPy", s.__version__)
        general_identity()
        moving_frame()
    except Exception as err:
        print(f"INCOMPLETE: {err}",file=sys.stderr)
        sys.exit(3)
    print("All listed axis identities passed.")

