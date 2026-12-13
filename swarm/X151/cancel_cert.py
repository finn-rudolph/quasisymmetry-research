"""Exact tests at finite nonzero curvature with leading signed cancellation."""
from fast_faces import *
from angular_pole import derive,weights as polarweights

def pole():
    r,F=sign(*allrows())
    k,G,K=sy.symbols('k G K')
    I,B,h20,h02,pp=sy.symbols("I2 b11 b20 b02 pp")
    u=dict(x=1,k=k,ki=1/k,J=J,nu=n,ni=1/n)
    w=dict(x=1)
    for i in range(4):
        u[f'R{i}']=2*sy.factorial(i)
        u[f'q{i}']=G*sy.rf(-1,i)/2
        w[f'R{i}']=i+1
        w[f'q{i}']=i-1
    check=[]
    for j,name in enumerate(("Q","C","J")):
        b=group(r,F[name],**w)
        assert max(b)==j+2
        z=coeff(r,b[max(b)],u)
        z=sy.expand(z.subs({pp:2+2*h02-4*h20-d})).subs(I**2,K+3*J*B)
        check.append(sy.expand(z*[3,-4*J,3*k*k][j]))
    print("x pole polynomials",check)
    sol=sy.solve(check,(G,K,d))
    print("only residues",sol)
    assert sol=={G:-10*k**2/57,K:185*k**2/228,d:sy.S.One/19}

def bounded():
    r,F=derive()
    # u=k-k0, p~u^-a with its coefficient set to 1. D log u ~ k/u^(a+1).
    # G~G1 u, G1=-k/2. p+JT=R~2p, D log R=A+J B.
    k=sy.Symbol('k')
    A=k/2
    B=J*k*(a+sy.S.Half)
    U=dict(p=1,T=-J,G=-k/2,gi=-2/k,a=A,b=B,b1=-(a+1)*k*B,
            k=k,ki=1/k,nu=n,ni=1/n)
    f=F["B"]
    for u,v in [(0,1),(1,0),(1,1)]:
        w=group(r,f,**polarweights(u,v,v,0,v))
        assert max(w)==3*(u+v)
        if (u,v)==(1,1):
            z=sy.factor(coeff(r,w[max(w)],U)-2*(a+1)**2*k**2*B)
            print("G zero, B-b''",z)
            assert z==-J*a*k**3*(a+1)*(2*a+1)
    for u,v in ((1,0),(0,1),(1,1)):
        h=group(r,f,**polarweights(u,0,v,0,0))
        print("G nonzero bound",u,v,max(h))
        assert max(h)<=3*u+2*v
    b=group(r,f,b=1,b1=2)
    assert max(b)<=2
    assert max(group(r,f,a=1,b=1,b1=2))<=3 and f.degrees()[r.idx["b1"]]<=1
    assert max(group(r,F["A"],a=1,b=1))<=2
    print("bounded components, polar velocity bound",max(b))

if __name__=='__main__':
    pole()
    bounded()
    print("EXACT_CANCELLATION_CHECK_PASS")
