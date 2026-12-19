"""Recheck the real sinusoid projection by a one-ended Cartesian expansion."""
import sys
import traceback
from nonreal import ends
from sinusoid import rows
from flint import fmpq_mpoly_ctx


def main():
    calc=ends(real=True)
    b,f=rows(True)
    ctx=fmpq_mpoly_ctx.get("z w g t R D H W O C I J".split())
    u,_,g,v,m,d0,_,W,_,c12,I,j=ctx.gens()
    mp=dict(g=g,v=v,m=m,D=d0,W=W,c12=c12,I=I)
    # s times the sinusoid t and s^2 times L0
    t=(1+2*u+(1+4*m)*u**2)/4
    L=t*t-u*v*t-u**2*v*m
    U=16*g*L
    for label,key,deg,fac in (('Q','Q2',2,1),('C','C32',5,2),('M','Q3',8,3)):
        cut=4 if label=='C' else 5
        high=deg+3-cut
        x=ctx.constant(0)
        for (row,i),q in f.items():
            if row!=key or i<high:continue
            assert i<=deg
            assert all(not e or k in mp for k,e in zip(b.names,q.degrees()))
            data=q.compose(*(mp.get(k,ctx.constant(0)) for k in b.names),ctx=ctx)
            x+=data*u**(deg-i)*t**i
        guess=(u**2*U**3*(16*g)**fac*x)%(u**cut)
        diff=(calc[label]-guess)%(u**cut)
        print(label,"orders",high,"to",deg,len(guess),"terms",len(diff),"mismatches")
        assert not diff
    print("All eight real coefficients match at one end.")


if __name__=="__main__":
    try:main()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
