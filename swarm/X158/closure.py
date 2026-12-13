"""Rigorous real Taylor enclosures of the displacement between consecutive extrema."""
import sympy as s
from flint import arb
from survivor import complete,ball

def step(row,x,h,c,d,v,N,error):
    # Frame columns (tangent, U, V), followed by the scaled position.
    # Compute normalized derivatives through N. Real component remainder
    # is bounded uniformly by (16 |h|)^(N+1), proved in sharpness.md.
    T,U,V,Y=([a] for a in row)
    C,S=[x.cos()],[x.sin()]
    for j in range(1,N):
        C.append(-S[-1]/j)
        S.append(C[-2]/j)
    for j in range(N):
        tc=uc=ts=vs=arb(0)
        for k in range(j+1):
            tc+=C[k]*T[j-k]
            uc+=C[k]*U[j-k]
            ts+=S[k]*T[j-k]
            vs+=S[k]*V[j-k]
        T.append((c*uc-d*vs)/(j+1))
        U.append((-c*tc+v*V[j])/(j+1))
        V.append((d*ts-v*U[j])/(j+1))
        Y.append(T[j]/(j+1))
    def horner(seq):
        z=seq[-1]
        for a in reversed(seq[:-1]):z=z*h+a
        return z+error
    return list(map(horner,(T,U,V,Y)))

def enclose(A,v,w,pieces=64,N=64):
    a,b=((A+1)/2).sqrt(),((A-1)/2).sqrt()
    c,d=(a+b)/w,(a-b)/w
    # Column sums in absolute value of the skew coefficient matrix and its derivatives.
    assert max(abs(c)+abs(d),abs(c)+abs(v),abs(d)+abs(v))<16
    h=arb.pi()/(2*pieces)
    ratio=s.Rational(2,5)
    assert 16*h<ball(ratio)
    error=arb(0,ball(ratio**(N+1)))
    F=[[arb(int(i==j)) for j in range(4)] for i in range(3)]
    for j in range(pieces):
        F=[step(row,h*j,h,c,d,v,N,error) for row in F]
    # Agreement checks at the endpoint. No orthogonalization of the enclosure.
    for i in range(3):
        for j in range(3):
            assert int(i==j) in sum(F[k][i]*F[k][j] for k in range(3))
    nend=[-row[2] for row in F]
    y=[row[3] for row in F]
    z=y[0]*nend[2]-y[2]*nend[0]
    print('Taylor steps, degree, component error per step',pieces,N,error)
    print('scaled displacement',*(q.str(21) for q in y))
    print('final normal',*(q.str(21) for q in nend))
    print('triple product',z.str(21),flush=True)
    assert ball("0.0855")<z<ball("0.0856")
    return z

def main():
    _,A,v,w=complete()
    z=enclose(A,v,w)
    print('PASS NONCLOSURE, EVERY REPEAT')
if __name__=='__main__':main()
