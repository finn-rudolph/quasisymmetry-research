"""Recheck the ordinary inputs to mixedends, using X152 Lift and row source."""
import sys
import traceback
from pathlib import Path
from flint import fmpq as Q
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'X152'))
from ordinary import Lift, more
from ftilt import lift_fast
from elimh import rows
from lres import pull


def main():
    data=more()
    lift_fast(data)
    h,_,_=rows(1,3)
    for first in (True,False):
        a=Lift(1,3,data,first)
        if first:a.replace(b11=a.z)
        a.step(0)
        f1=a.step(1)
        f2=a.step(2)
        a.replace(I4=a.solve(f2['M'],'I4'))
        f3=a.step(3)
        assert not a.X[1] and not a.V[1] and not a.U[2]
        assert a.V[2]==3*a.X[2]+a.n**2
        assert a.V[3]==4*a.X[3] and a.X[3]==(2*a.g['a']/1889 if first else a.z)
        assert pull(h,a,a.red(a.n*a.U[1]))==h.Z
        # Coefficients of -2 D^2 K + 6 D(Kx) - 6 n^2 f + 4 n^2 K.
        for j in range(4):
            d2=sum((a.V[i]*(6-2*(j-i))*a.V[j-i] for i in range(j+1)),a.z)
            dx=sum((a.V[i]*(3-(j-i))*a.X[j-i] for i in range(j+1)),a.z)
            xx=sum((a.X[i]*a.X[j-i] for i in range(j+1)),a.z)
            expected=12*a.X[3] if j==3 else a.z
            assert a.red(-2*d2+6*dx-6*xx-2*a.n**2*int(j==2))==expected
        print("linear Z, Riccati and four ordinary principal coefficients agree, first allowed",first)
        if first:
            m=a.red(a.n**2*f1['M'])
            q=a.red(a.n**2*f3['B'])
            for f in (m,q):assert f==a.g['a']*a.diff(f,'a')
            r=a.red(q*a.diff(a.diff(m,'a'),'c12')-m*a.diff(a.diff(q,'a'),'c12'))
            assert r==Q(34255157266,170246125)*a.g['a']
            print("first allowed, linear pole combination",r)
        else:
            assert f3['M']==-6*a.g['c']
            print("first absent, linear pole M3",f3['M'])
    a=h
    print("linear second growing amplitude",a.B)
    assert a.red(a.inv(a.B)*a.B)==1
    print("linear h2 and rising second amplitude both invertible")
    print("checks passed")


if __name__=="__main__":
    try:main()
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
