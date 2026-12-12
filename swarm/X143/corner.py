"""Checks for the critical axisymmetric control and nearby low rows.

Run via swarm/sw run X143 swarm/X143/corner.py.
"""
import traceback
from laurent import Q,solve,bb,sc,add,sub,exactdeg,filt,term
from trace import physical


def check_extraction(X,p,data):
    # X[2] stores the vertical component divided by i.
    for s in (1,-1):
        pure = sub(sc(Q(1,2),add(X[0],sc(s,X[2]))),sc(Q(1,8),p))
        found = filt(pure,lambda d,n,m,h: d>=2 and n==s*d)
        expected = add(*(term(N,s*N,k+2*s*N,c,h) for N,k,sign,c,h in data if sign==s))
        assert found==expected


def exceptional():
    Nmax=8
    for gam,opposite in [(Q(0),Q(0)),(Q(1,4),Q(1,4)),(Q(-1,7),Q(2,9))]:
        data=[(2,0,-1,gam,0),(2,0,1,opposite,0)]
        for N in range(2,Nmax+1):
            data.append((N,2-2*N,1,1,N))
        data.append((2,-4,1,1,1))
        X,B,p=solve(data,Nmax+1)
        check_extraction(X,p,data)
        F=bb(B,B,4)
        S=physical(X,p,4)["S"]
        for N in range(2,Nmax+1):
            assert p.get((N+1,N-1,0,N),0) == 4*N-16*gam
        assert F.get((4,0,-4,3),0)==3+18*gam
        assert F.get((2,0,-4,1),0)==Q(-2,3)
        def row(d,n,tag):
            return S.get((d,n,2*n-4,tag),Q(0))
        assert row(1,1,1)==Q(4,3)
        assert row(3,1,3)==-18+24*gam
        assert row(3,3,3)==2-8*gam
        # Eliminate the row n=1 with h2/r=(27/2-18*gam)*h3, then
        # shift from that value to 12-12*gam by adding the row n=3.
        a=12-12*gam
        combined=row(4,0,3)+a*row(2,0,1)
        # The contour term proportional to (2*a0+a1) need not vanish
        # if the upper and lower order-3 equations are inconsistent.
        lower=row(3,1,3)+a*row(1,1,1)
        upper=row(3,3,3)
        assert lower==-upper
        adjusted=combined+2*(1-2*gam)*lower
        assert adjusted==-10+52*gam
        assert adjusted+Q(13,2)*upper==3
        print("gamma",gam,"opposite",opposite,"P_(N+1)=4N-16gamma checked at N=2..8")
        print("  h2/(r h3)",a,"lower",lower,"upper",upper,"n=0",combined,
              "after contour subtraction",adjusted,"after both eliminations",adjusted+Q(13,2)*upper)


def gauges():
    for N in range(2,7):
        data=[(N,-2*N-2,1,1,1),(N,2*N+2,-1,1,2)]
        X,B,p=solve(data,N+2)
        check_extraction(X,p,data)
        S=physical(X,p,N+1)["S"]
        assert not S
        assert p.get((N+1,N+1,0,1))==-4
        print("relabeling column N",N,"S_N=0, P_(N+1)",p.get((N+1,N+1,0,1),0),
              "nonzero rows at N+1",len(exactdeg(S,N+1)))


if __name__=="__main__":
    try:
        exceptional()
        gauges()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
