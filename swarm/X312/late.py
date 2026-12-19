"""Enclose an actual P5 meeting and its angle using only 256-bit ball arithmetic.

A predictor merely chooses decimal rational centers. The tests from these centers
onward have no dependency on its accuracy or on previous asymptotics.
"""
import sys
import traceback
from pathlib import Path
import mpmath as mp
import sympy as sp
from flint import fmpq,arb,ctx

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"M185"/"brief"))
from branches import A,r,x,F,D1,PP,VN

s,d,t=sp.symbols('s d t')
sub={A:1+d*s,r:-1/s,x:t*s}
def polynomial(u):
    return sp.Poly(sp.cancel(u.subs(sub)),s,d,t,domain=sp.QQ)
f,g=polynomial(s*F),polynomial(s**2*D1)
fp,wave=polynomial(PP),polynomial((A*A-1)*x*VN**2)


def center(j):
    """Approximation via a finite truncation. No assertion here."""
    N=2*j
    ev=sp.lambdify((s,d,t),(f.as_expr(),g.as_expr()),"mpmath")
    def eq(H,D,T):
        u,v=(H+D/2)/T,D/(2*T)
        def diag(m):
            return 2*m*(1-u/(m*m-(H+1)**2)-v/(m*m-(H-1)**2))
        def off(m):
            return 4*u*v*((m+1)/((m+1)**2-H**2))**2
        a=b=0
        for k in range(32,0,-2):
            a=off(N-k)/(diag(N-k)-a)
            b=off(N+k-2)/(diag(N+k)-b)
        return (*ev(1/H,D,T),diag(N)-a-b)
    with mp.workdps(55):
        z=mp.findroot(eq,(N-mp.mpf(4)/3,mp.mpf(4)/27,mp.mpf(3)/2))
        return [int(mp.nint(c*10**25)) for c in z]


def evalq(poly,h,D,T):
    S=1/h
    return sum(arb(fmpq(int(c.p),int(c.q)))*S**a*D**b*T**l
               for (a,b,l),c in poly.terms())


def prove(j,values):
    print("j",j,"integer centers / 10^25", *values)
    N=2*j
    h0,d0,t0=(arb(fmpq(z,10**25)) for z in values)
    eps=arb(fmpq(1,10**10))
    rad=arb(fmpq(1,10**12))
    h=h0+arb(0,eps)
    D=d0+arb(0,rad)
    T=t0+arb(0,rad)
    assert h>N-2 and h<N-1 and D>0 and T>0
    def B(u,v):
        return ((u-4*v/27)/54,v/72)
    cols=[B(evalq(f.diff(a),h,D,T),evalq(g.diff(a),h,D,T)) for a in (d,t)]
    for i in range(2):
        norm=sum(abs(int(i==k)-cols[k][i]) for k in range(2))
        assert norm<arb(1)/2, norm
    for b in B(evalq(f,h,d0,t0),evalq(g,h,d0,t0)):
        assert abs(b)<rad/2, b
    slope=evalq(fp,h,D,T)
    amp2=evalq(wave,h,D,T)
    assert slope<0 and amp2>0
    print("uniform contraction passed, pressure slope",slope.str(10),"wave^2",amp2.str(10))

    rho=arb(fmpq(1,50))
    def solve(H):
        u,v=(H+D/2)/T,D/(2*T)
        L=2*(u*v).sqrt()
        def diag(m):
            return 2*m*(1-u/(m*m-(H+1)**2)-v/(m*m-(H-1)**2))
        def off(m):
            return L*(m+1)/((m+1)**2-H**2)
        a=arb(0)
        K=abs(off(0))
        for m in range(2,N,2):
            w=diag(m)-off(m-2)*a
            assert w>0
            a=off(m)/w
            assert abs(a)<rho
            K*=abs(a)
        assert K>0
        assert off(N)>0 and diag(N+2)>0
        assert off(N)<rho*(diag(N+2)-rho*off(N))
        b=arb(0,rho)
        for k in range(32,0,-2):
            b=off(N+k-2)/(diag(N+k)-off(N+k)*b)
            assert abs(b)<rho
        return diag(N)-off(N-2)*a-off(N)*b,K,a,b

    left,right=solve(h0-eps)[0],solve(h0+eps)[0]
    print("endpoint Schur signs",left.str(7),right.str(7))
    assert left*right<0
    residual,K,a,b=solve(h)
    assert residual.contains(0)
    print("absolute C_0 z_2 at z_N=1",K.str(9))
    # Bound squared norm. Include all contributions from -N,N and their
    # immediate neighbors in z. For P include four frequencies around each peak.
    p,q=((h+D/2)/T).sqrt(),(D/(2*T)).sqrt()
    win={N:arb(1),N-2:a,N+2:b,N-4:arb(0,rho**2),N+4:arb(0,rho**2)}
    win.update({-k:v for k,v in win.items()})
    zn=2*(1+a*a+b*b)+arb(0,4*rho**4/(1-rho*rho))
    pn=sum(((p*win[l+1]+q*win[l-1])/(l-h))**2
           for m in [N,-N] for l in [m-3,m-1,m+1,m+3])
    tail=(p+q)**2*4*rho**4/((1-rho*rho)*(N-1-h)**2)
    nu=(zn+pn+arb(0,tail)).sqrt()
    R=nu/K
    pi=arb.pi()
    # |T-T(0)| <= 4 cmax, cmax^2 <= Kmax / (X h^2)
    A0=1+D/h
    Kmax=A0+(A0**2-1).sqrt()
    c2=Kmax/(h*T)
    assert 8*c2<1 and R>pi
    sine=pi*(1-4*c2+arb(0,4*c2))/(2*(R+arb(0,pi)))
    pred=2*arb(3*j).sqrt()*(arb(803)/2592).exp()*(
        arb(2).exp()/(36*arb(3*j).sqrt()*j))**j
    print("sin(Theta)",sine.str(10),"ratio to asymptotic", (sine/pred).str(10))
    print("log10 sin(Theta)",(sine.log()/arb(10).log()).str(12))
    assert abs(sine/pred-1)<arb(1)/10
    exponent={100:391,1000:5425,10000:69261}[j]
    assert arb(10)**(-exponent)<sine<arb(10)**(1-exponent)


def main():
    ctx.prec=256
    vals={100:(1986669322169803383206744277,1487101295662755021724528,14935545016797548030687628),
          1000:(19986666924695191579746311537,1482051064962792767659348,14993522089103145158991675),
          10000:(199986666692395092138822592892,1481538514775652779919683,14999351887530201615808189)}
    for j,box in vals.items():
        prove(j,box)
    print("PASS. Existence by sign and contraction. No rationality test.")


if __name__=="__main__":
    try:main()
    except Exception:
        traceback.print_exc()
        print("FAIL. Finite interval proof incomplete.")
        raise SystemExit(3)
