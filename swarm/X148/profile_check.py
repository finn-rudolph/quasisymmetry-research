"""Certified endpoint shooting with Arb hypergeometric balls for helical.md."""
from flint import acb, arb, ctx, fmpq
import sys
ctx.prec=256

def demand(cond,msg):
    if not cond:
        print("INCOMPLETE:",msg)
        sys.exit(3)

def shoot(p,g):
    # r^p 2F1(a,b;p+1;-r^2/d^2) at r=1. a+b=p+g/2, a*b=g*(p+C)/4.
    C=p*(p+2)
    z=acb(-2**20)
    g=arb(g)
    k=(C*g-p*p-g*g/4).sqrt()
    a=acb((p+g/2)/2,k/2)
    b=a.conjugate()
    c=p+1
    h=z.hypgeom_2f1(a,b,c)
    w=(p+C)*h+2*z*a*b/c*z.hypgeom_2f1(a+1,b+1,c+1)
    demand(h.imag.contains(0) and w.imag.contains(0), "conjugate pairing failed")
    return h.real,w.real

lo=fmpq(607,1000)
hi=fmpq(629,1000)
print("QH d=2^-10. Trial signs",shoot(3,lo)[1].str(12),shoot(3,hi)[1].str(12))
demand(shoot(3,lo)[1]>0 and shoot(3,hi)[1]<0,"initial bracket")
for _ in range(55):
    mid=(hi+lo)/2
    out=shoot(3,mid)[1]
    if out<0: hi=mid
    elif out>0: lo=mid
    else: demand(False,"uncertain sign")
print("lo",lo,"W3",shoot(3,lo)[1].str(12))
print("hi",hi,"W3",shoot(3,hi)[1].str(12))
g=arb(lo).union(arb(hi))
print("gamma in",g.str(20))
for p in (1,2,3):
    H,W=shoot(p,g)
    print("p",p,"H",H.str(12),"W",W.str(12))
    if p<3:
        demand(W>0 or W<0, f"coincidence p={p}")
    else:
        demand(H>0,"sign at root")
k=(15*g-9-g*g/4).sqrt()
L=arb(1024).log()
demand(9-15*g/2>0,"initial positive potential")
demand(k*L+arb.pi()/2<2*arb.pi()-(k/(15-g/2)).atan(),"Sturm bound")
print("kL+pi/2", (k*L+arb.pi()/2).str(12), "<", (2*arb.pi()-(k/(15-g/2)).atan()).str(12))
d2=arb(1)/1024**2
A=(1+d2-d2*(d2/(1+d2))**(g/2))/(4*(2+g))
print("A_*",A.str(14))
print("All interval enclosures passed")

