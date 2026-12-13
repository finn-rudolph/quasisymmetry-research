"""Complete exact pole and coefficient checks for bounded rational torsion at infinity."""
from infty_series import Infinity,YS,sy
from linear_ind import matrix,R,Y
from fast_series import fast
from pole7 import build,group
from mix_profile import test as mixed
from double_prove import test as double
from fractions import Fraction

def pencil(a,F):
    F={j:F[j] for j in ('Q','C')}
    for case in (0,1,3):
        H=YS[case]
        m=matrix(a,F,case==3)
        det=sy.factor(sy.rem(m.det(),Y*Y-sy.Rational(int(H.p),int(H.q)),Y))
        assert det.free_symbols<={R}
        roots=sorted(sy.ground_roots(det,R))
        print("pencil",case,det,"rational roots",roots,flush=True)
        assert roots==[[-2,5],[-3,-2],[],[1,2,3,4]][case]

def fast_test(source):
    r=Infinity(3,2,source)
    g=r.g
    A,n,P,B=[g[t] for t in ("A","nu","P","b11")]
    u=fast(r,1)
    assert u["C43"]==-32*P
    r.replace(dict(P=r.zero))
    u=fast(r,2)
    b02=r.pivot(u["Q"],"b02")
    print("fast order 1 gives -32 V1, order 2 gives b02",b02)
    z=r.map(u["C43"],b02=b02)
    assert z==-32*(2*A*A+n*n)/5
    assert not r.U[2] and r.X[2]==-A*A-n*n
    r.rules.insert(0,g["S"]**2+r.one/2)
    assert r.map(b02,A=g["S"]*n)==g["b20"]+(g["d"]-7)/12+B*g["S"]
    r.replace(dict(A=g["S"]*n,b11=r.zero,b02=g["b20"]+(g["d"]-7)/12))
    v=fast(r,3)
    p=r.pivot(v["M"],"c30")
    print("fast c30",p,flush=True)
    assert p.derivative(r.idx["S"])==7*(g['c03']-g['c21'])/5
    r.replace(dict(c03=g["c21"]))
    v=r.plug(v,dict(c03=g["c21"]))
    c30=r.pivot(v["M"],"c30")
    t=r.pivot(r.map(v["C"],c30=c30),"t")
    print("fast t",t,flush=True)
    assert not t.degrees()[r.idx["S"]]>0

def tilt_test(source):
    for case in [0,1]:
        r=Infinity(case,2,source)
        g=r.g
        r.norm()
        w=r.step(1,0)
        # The two affine equations in Delta have different roots if b11 != 0.
        roots=[]
        for key in ("M","C43"):
            h,z=divmod(w[key],g["b11"])
            assert not z
            h=r.map(h,b02=g["b20"]+g["W"])
            root=r.pivot(h,"W")
            assert root.is_constant()
            roots.append(root)
        print("linear tilt",case,"incompatible Delta",list(map(str,roots)),flush=True)
        assert roots[0]!=roots[1]
        r.replace(dict(b11=r.zero))
        assert not r.X[1] and not r.V[1]
        r.step(2,0)
        assert not r.U[2]

def check_regular(a,F):
    z=group(a,F["M"],**{f"P{j}":j-Fraction(1,2) for j in range(4)},**{f"T{j}":j-1 for j in range(4)})
    b=a.g
    assert max(z)==3 and z[3]==4*a.ki**2*(b["P1"]*b["P3"]+b["P2"]**2)
    print("finite double zero",z[3],flush=True)
def main():
    a,F=build()
    check_regular(a,F)
    pencil(a,F)
    F['C43']=F.pop("N")
    src=(a,F)
    fast_test(src)
    tilt_test(src)
    mixed(src)
    for j in [0,1]:
        double(j,(a,{k:F[k] for k in ("Q","C","M")}))
    print("EXACT_BOUNDED_RATIONAL_TORSION_PASS")
if __name__=='__main__':main()
