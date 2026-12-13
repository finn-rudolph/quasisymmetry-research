"""Independent full-period integration using a parallel normal frame, t=n*l."""
from flint import arb, fmpq, ctx
import sympy as sp

def dot(x,y):
    return sum(i*j for i,j in zip(x,y))

def monodromy(alpha,ratio,n):
    # Complex Bishop curvature is a sum of two uniform rotations.
    a,b=((alpha+1)/2).sqrt()/n,((alpha-1)/2).sqrt()/n
    assert a+b<6 and abs(ratio)<1 and 1/n<2
    h=arb.pi()/160
    assert h*16 < arb(fmpq(1,3))
    degree=42
    remainder=arb(0,arb(fmpq(1,3**(degree+1))))
    basis=[[arb(int(i==j)) for j in range(4)] for i in range(3)]
    def advance(row):
        T,M,N,Y=([x] for x in row)
        for d in range(1,degree+1):
            T.append((dot(M,C[d-1::-1])+dot(N,S[d-1::-1]))/d)
            M.append(-dot(T,C[d-1::-1])/d)
            N.append(-dot(T,S[d-1::-1])/d)
            Y.append(T[d-1]/(d*n))
        def at_end(values):
            q=arb(0)
            for v in reversed(values):
                q=q*h+v
            return q+remainder
        return [at_end(vals) for vals in (T,M,N,Y)]

    for j in range(160):
        C,S=[0]*degree,[0]*degree
        for scale,freq in [(a,ratio-1),(b,ratio+1)]:
            phase=j*h*freq
            x,y=scale*phase.cos(),scale*phase.sin()
            for d in range(degree):
                C[d]+=x
                S[d]+=y
                x,y=-freq*y/(d+1),freq*x/(d+1)
        basis=[advance(row) for row in basis]
    theta=arb.pi()*ratio
    c,s=theta.cos(),theta.sin()
    # Return to the Frenet basis at pi, where the normal points at (r+1)*pi.
    R=[[t,-c*m-s*q,s*m-c*q] for t,m,q,y in basis]
    Y=[row[3] for row in basis]
    for i,row in enumerate(R):
        for j,other in enumerate(R):
            assert int(i==j) in dot(row,other)
    axis=[R[i-1][i-2]-R[i-2][i-1] for i in range(3)]
    mag=dot(axis,axis)
    assert mag>0
    drift=abs(dot(axis,Y))/mag.sqrt()
    assert drift>arb(fmpq(17,40))
    print('full-period absolute axial drift',drift.str(20))

def ball(q):
    return arb(fmpq(int(q.p),int(q.q)))

def verify_roots(H,ratio,p,forced):
    ctx.prec=256
    assert H.count_roots(1,sp.oo)==3
    accepted=0
    for (low,hi),m in H.intervals(inf=1,eps=sp.Rational(1,10**60)):
        assert m==1 and low>1 and H.eval(low)*H.eval(hi)<0
        a=ball(low)+arb(0,ball(hi-low))
        r=arb(0)
        for coeff in ratio.all_coeffs():
            r=r*a+ball(coeff)
        x=(a-4*r)/(2*(a*a-1)*r*r)
        print('A, r, x',a.str(16),r.str(16),x.str(16))
        if x<0:
            continue
        assert x>0
        accepted+=1
        n=x.sqrt()
        pp2=sum(ball(c)*a**int(term.as_powers_dict()[sp.Symbol('A')])*
                r**int(term.as_powers_dict()[sp.Symbol('r')])*
                n**int(term.as_powers_dict()[sp.Symbol('o')])
                for c,term in (t.as_coeff_Mul() for t in sp.Add.make_args(sp.expand(p))))
        assert not pp2.contains(0)
        print('pp2',pp2.str(18))
        if forced:
            V=n*(1-2*a*x*r*r)/4
            assert not V.contains(0)
            print('V',V.str(18))
        monodromy(a,r,n)
    assert accepted==2
