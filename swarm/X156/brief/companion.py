"""Algebra check of the pilot. Frame identities are inputs, with arbitrary arclength jets."""
import sys
import sympy as s


def check(name, expr):
    remainder = s.cancel(expr)
    if remainder != 0:
        raise ValueError(f"{name} has residual {remainder}")
    print(name, "OK")


def main():
    w, x, y, x1, y1, x2, y2, lam, gamma, m = s.symbols("w x y x1 y1 x2 y2 lam gamma m")
    nu = 1/w
    derivative = {w: 2*w*x, x: x1, y: y1, x1: x2, y1: y2, m: 2*nu*y}

    def dot(expr):
        return sum(v*expr.diff(k) for k, v in derivative.items())

    r = x*x+y*y
    E = r+w/4
    tau = y+lam/2
    S = x*y1-y*x1+(E+r)*y
    H = 2*E**2+w**2/16-(x1-2*y*y)**2-(y1+2*x*y)**2
    qk = x1+x*x-tau*tau
    Lk = -y1-2*x*tau
    Wlog = nu*(w-x1+x*x+3*tau*tau-2*lam*tau)
    Wx = dot(Wlog) + x - 2*nu*y*Lk
    Wy = dot(nu*Lk)+lam-2*nu*y*qk-gamma/2
    WE = 2*x*Wx+2*y*Wy+w*Wlog/2
    G = H-lam*S-lam**2*E/2
    C = lam-gamma/2
    check("WE with E derivatives retained", WE-(7*E/2-3*lam**2/8-2*nu*G+2*C*y+nu*(4*x*dot(E)-dot(dot(E)))))
    VE = 2*x*dot(Lk)+2*y*(dot(qk)+w*x)+w*Lk/2
    check("VE with E derivatives retained", VE+2*dot(S)-(4*y-lam)*dot(E))

    a, b, c, d, e, u, v = s.symbols("a b c d e u v")
    Q = a*u**4+4*b*u**3*v+6*c*u*u*v*v+4*d*u*v**3+e*v**4
    DQ = Q.diff(u,2)+2*m*Q.diff(u,v)+(m*m+nu**2)*Q.diff(v,2)
    check("trace vv", DQ.diff(v,2)-24*(c+2*d*m+e*(m*m+nu**2)))
    check("trace uv", DQ.diff(u,v)-24*(b+2*c*m+d*(m*m+nu**2)))
    k, z, t, g = s.symbols("k z t g")
    physical = Q.subs({u:k*z, v:t/k+m*k*z})
    V2trace = k*k*(physical.diff(z,2)+physical.diff(t,2)).diff(t,2)
    check("Frenet trace vv", V2trace-k*k*DQ.diff(v,2).subs(w,k**2))
    round_data = {a:g/8, b:0, c:g/24, d:0, e:g/8}
    check("simple zero", V2trace.subs(round_data)-g*((1+3*m*m)*k*k+3/(k*k)))
    check("X154 (87), k=2 in that paper", V2trace.subs(round_data).subs({k:1,m:0,g:8})-32)
    t = s.Symbol("t")
    P = b+3*c*t+3*d*t**2+e*t**3
    check("cubic combination", (DQ.diff(u,v)+m*DQ.diff(v,2))/24-P.subs(t,m)-(d+e*m)*nu**2)

    h, dh = s.symbols("h dh")
    motion = {x1:(2*y-h)*y-w/4, y1:(h-2*y)*x}
    check("energy", dot(E).subs(motion))
    check("moving S", (S-r*h-w*y/2).subs(motion))
    check("moving H", (H-2*E**2+h*S).subs(motion))
    Sm = S.subs(motion)
    Gm = G.subs(motion)
    derivative[h] = dh
    check("moving S derivative", dot(Sm).subs(motion)-r*dh)
    D = r*h+E*y+lam*r/2
    check("moving companion", (dot(nu*Gm-C*y)-dot(m)*r*dh
                                +2*nu*(x*Gm+D*dh+C*x*(h-2*y)/(2*nu))).subs(motion))

    A, B, D, Z = s.symbols("A B D Z")
    Qsq = (A*u**2+2*B*u*v+D*v**2)**2
    mean = Qsq.diff(u,2)+Z*Qsq.diff(v,2)
    check("quadratic tilt", D*mean.diff(u,v)-B*mean.diff(v,2)-16*B*(A*D-B**2))
    print("PASS")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print("INCOMPLETE", exc, file=sys.stderr)
        sys.exit(3)
