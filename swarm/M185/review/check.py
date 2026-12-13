"""Short checks for M185. Run with SW_THREADS=1 SW_MEM_GB=2 swarm/sw run M185 swarm/M185/review/check.py."""
import sympy as s
from flint import arb, acb, ctx
from brief.signs import point, ball, ev
from brief.branches import A, r, x, F, D0, D1, PP, VN

ctx.prec = 200
Q = s.Rational
L = arb.pi()/2


def projection(D, prime):
    """Why z=0 is locally finite in the open physical domain.

    R = Res_x(F,D) = 16 A^2 r^4 (A^2-1) H. Primitivity in r and the
    degree-preserving irreducible specialization certify irreducibility
    over Q. The smooth rational point (0,0) ensures absolute irreducibility.
    Indeed the geometric factors are Galois conjugate and would all pass
    through that point. F has positive leader on the physical locus since
    r=0 is impossible and 3 A r^2-2 r+A>0. The linear pseudo-remainder
    gives a unique rational lift x generically on H. The exceptional base
    points are finite and every physical fibre is finite.

    Use the normalization of H minus finitely many points where A,r,x
    have poles or x(A^2-1)=0. It is a connected complex curve. In the
    rotating system of X164 controls the solution at L=pi/2 is entire
    in c,d,r by the iterated integral series. The choices of square roots
    defining c,d only swap them or negate both. Simultaneous negation
    preserves z by negating both frame normals. Swapping c,d corresponds
    to the frame (-T,-V,-U) evaluated at L-t and displacement Y(L-t)-Y(L).
    This preserves orientation and swaps the two endpoint normals while
    negating displacement. In both cases a constant proper rotation
    restores the standard initial frame without changing z.

    Thus z is single valued holomorphic there and nonzero somewhere by
    the endpoint signs (the arcs give ordinary points arbitrarily near).
    Its zeros are isolated. Even near an exceptional physical point an
    accumulating sequence of distinct zeros would lift to a subsequence
    converging on the compact normalization, with finite limiting A,r,x
    and x(A^2-1) nonzero, contradicting isolation. This proves only local
    finiteness. No control at deleted points is claimed.
    """
    # On A>1, x>0, r=0 is impossible. F is quadratic with positive leader.
    assert s.factor(F.subs(r, 0) + 2*(A**2-1)*x + 3*A) == 0
    assert s.expand(F.coeff(x,2)-4*r**2*(A**2-1)*(3*A*r**2-2*r+A)) == 0
    H = s.cancel(s.resultant(F,D,x)/(16*A**2*r**4*(A**2-1)))
    assert s.Poly(H,A,r,domain=s.ZZ).degree(r) == 11
    assert s.Poly(H,r).content() == 1
    f = s.Poly(H.subs(A,2),r,modulus=prime)
    assert f.degree() == 11 and f.is_irreducible
    assert H.subs({A:0,r:0}) == 0 and H.diff(r).subs({A:0,r:0}) == -504
    # A unique rational lift off finitely many points.
    rem = s.Poly(s.prem(D,F,x),x)
    assert rem.degree() == 1 and s.degree(rem.LC(),r) == 11
    assert not s.Poly(rem.LC(),A,r).rem(s.Poly(H,A,r)).is_zero
    print('projection: primitive, degree 11 irreducible at A=2 mod',prime,
          'smooth origin, nonzero linear remainder')


def bishop(a,b,n,R):
    """Independently integrate the untwisted frame. Its complex curvature in t
    is (a exp(i(R-1)t) + b exp(i(R+1)t))/n. At the right endpoint the normal
    has coordinates (sin(R L), -cos(R L)). For |R|<1, (a+b)/n<3, a>b>0,
    order l derivatives of the frame generator have column sums <=6*2^l.
    Thus normalized frame derivatives are <=8^j by the product rule
    (sum 6*2^l/l!*8^(j-l) over l=0..j and divide by j+1). Start at each
    real time from orthonormality. The same bound holds for positive orders
    of scaled position, so each Taylor remainder is <= (8h)^(N+1).
    """
    assert a>b>0 and (a+b)/n<3 and abs(R)<1
    h, N = L/32, 40
    err = arb(0,(8*h)**(N+1))
    rows = [[arb(int(i==j)) for j in range(4)] for i in range(3)]
    for m in range(32):
        k = [acb(0) for _ in range(N)]
        for amplitude, speed in ((a/n,R-1),(b/n,R+1)):
            w = acb(0,speed)
            term = amplitude*(w*(m*h)).exp()
            for j in range(N):
                k[j] += term
                term *= w/(j+1)
        for i,row in enumerate(rows):
            T, P, B, Y = ([entry] for entry in row)
            for j in range(N):
                T.append(sum(k[l].real*P[j-l]+k[l].imag*B[j-l] for l in range(j+1))/(j+1))
                P.append(-sum(k[l].real*T[j-l] for l in range(j+1))/(j+1))
                B.append(-sum(k[l].imag*T[j-l] for l in range(j+1))/(j+1))
                Y.append(T[j]/(j+1))
            rows[i] = [sum(q*h**l for l,q in enumerate(seq))+err for seq in (T,P,B,Y)]
    N1 = [(R*L).sin()*p-(R*L).cos()*b1 for _,p,b1,_ in rows]
    return rows[0][3]*N1[2]-rows[2][3]*N1[0], N1[1]


def arc(D,mid,ends,width):
    # Affine interpolation of rounded endpoint data plus diagonal width
    # times (u,v). For fixed t in [-1,1] precondition F,D with the inverse
    # midpoint Jacobian. The coefficient 1-norm bounds the image and the
    # row sum of the two derivative norms bounds its infinity-norm Lipschitz
    # constant on the square. A strict contraction into the interior gives
    # one analytic solution there for each t by the implicit function theorem.
    t,u,v = s.symbols('t u v')
    aq = Q(mid,10**7) + t/2000
    w = s.diag(*[Q(d,10**6) for d in width])
    center = s.Matrix([(lo+hi+(hi-lo)*t)/2000000 for lo,hi in ends])
    y = center+w*s.Matrix([u,v])
    E = s.Matrix([F,D])
    J = E.jacobian([r,x]).subs(dict(zip((A,r,x),(aq,*center)))).subs(t,0)
    G = s.Matrix([u,v])-w.inv()*J.inv()*E.subs({A:aq,r:y[0],x:y[1]})
    for entry in G:
        terms = s.Poly(entry,t,u,v).terms()
        image = sum(abs(c) for _,c in terms)
        lip = sum((i+j)*abs(c) for (_,i,j),c in terms)
        assert image<Q(92,100) and lip<Q(18,100)
        print('image, Lipschitz bounds',ball(image).str(6),ball(lip).str(6))

    def controls(av,rv,xv):
        a, b, n = ((av+1)/2).sqrt(), ((av-1)/2).sqrt(), xv.sqrt()
        return (a,b,n,rv), ((a+b)/n,(a-b)/n,rv)

    unit = arb(0,1)
    av = ball(aq.subs(t,0))+unit/2000
    rv,xv = [ball(center[i].subs(t,0))+unit*ball(center[i].coeff(t)).abs_upper()
             +unit*ball(w[i,i]) for i in range(2)]
    assert av>1 and xv>0
    pp = xv*((av**2-1)*rv**2*xv+2*rv-av/2)
    vn = (1-2*av*rv**2*xv)/4
    assert (pp>0 if D==D0 else pp<0 and vn<0)
    print('whole arc: pp',pp.str(6),'V/n',vn.str(6))
    _, box = controls(av,rv,xv)
    for side in [-1,1]:
        aa = aq.subs(t,side)
        p = point(D,aa,float(center[0].subs(t,0)))
        ab,rb,xb = p
        # Resultant isolation gives a common root. The other F root is
        # negative and cannot solve D, a necessary extra check in signs.py.
        lead = ev(F.coeff(x,2),p)
        other = ev(F.coeff(x,0),p)/(lead*xb)
        assert lead>0 and xb>0 and other<0 and not ev(D,(ab,rb,other)).contains(0)
        for i,q in enumerate((rb,xb)):
            assert abs(q-ball(center[i].subs(t,side)))<ball(w[i,i])
        params, ref = controls(*p)
        z, cs = bishop(*params)
        assert side*z>0 and abs(cs)<ball(Q(99,100))
        print('A',aa,'z',z.str(13),'cos',cs.str(13))
        # Orthogonal propagators give ||delta frame||_2 <= integral of
        # ||delta generator||_2. In the rotating frame this is at most L
        # times the Euclidean length of (delta c, delta d, delta r).
        delta = L*sum(abs(q-p0).abs_upper()**2 for q,p0 in zip(box,ref)).sqrt()
        assert delta<(1-cs**2).sqrt() and delta<abs(cs)
        print('normal variation <=',delta.str(6),'< both |sin| and |cos| at endpoint')


if __name__ == '__main__':
    assert F.subs(A,1)==8*r-3 and s.expand(PP-x*((A**2-1)*r**2*x+2*r-A/2))==0
    assert s.expand(VN-(1-2*A*r**2*x)/4)==0
    for a,n,i in [(Q(5,3),Q(3,7),Q(2,5)),(Q(7,4),Q(5,2),Q(-1,3))]:
        f = F.subs({A:a,r:i/n,x:n**2})
        assert f != 0
        print('conserved.py off P5, F =',f)
    # The cf.py question for the printed decimals only, exact integer arithmetic.
    unit = 10**12
    for k in [714180271343,344274787209,404980158026,971064839319]:
        for q in range(1,300001):
            rem = k*q % unit
            if min(rem,unit-rem)<10*q:
                print(k,'/ 10^12 first q within 10^-11:',q)
                break
        else:
            print(k,'/ 10^12 no q <= 300000 within 10^-11')
    for j,(D,p,mid,ends,width) in enumerate([
            (D0,29,15695000,[(501115,501273),(518874,518122)],(2,2)),
            (D1,47,10553454,[(-869121,-891752),(2268580,2170050)],(500,2000))]):
        print('Gamma',j)
        projection(D,p)
        arc(D,mid,ends,width)
    print('PASS')
