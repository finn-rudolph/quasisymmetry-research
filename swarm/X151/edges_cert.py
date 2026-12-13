"""Exact unrestricted leading-weight certificates for growth over k=infinity."""
from fast_faces import *
import middle_faces as mid
from pole import blocks,faces
from zero_norm import coeff
B,U,N=sy.symbols("b11 b02 b20")
P=(12*U-12*N-d+2)*B+4*(sy.Symbol("c21")-sy.Symbol("c03"))

def upper(r,F):
    t,Fs=sign(r,F)
    fs=[]
    for name,slope,intercept in [('Q',2,2),('C',3,2),('J',3,2),('J0',4,0)]:
        f=Fs[name]
        for b in (1,2,Fr(3,2)):
            w=group(t,f,**weights(b))
            assert max(w)==slope*b+intercept
        z=value(t,w[max(w)])
        print("1<a<2",name,z,flush=True)
        fs.append(z)
        if name=='J':
            assert sy.expand(z+3*Y**3*a**3*P/(4*n))==0
            h=group(t,f,**weights(2))[8]
            r2=value(t,h,2)
            print('a=2 J',r2)
    rows=[sy.cancel(z/sc) for z,sc in zip([fs[0],fs[1],fs[3]],[Y**2*a/3,-J*Y**3*(a+1)/4,-Y**4/3])]
    assert rows[0]==a*d-4*a*g-4*a-16*g-4
    M,b=sy.linear_eq_to_matrix(rows,[g,d])
    det=sy.factor(M.row_join(b).det())
    print('matrix',M.row_join(b),'determinant',det)
    assert det==9*a**3*(a+2)*(185*a**3+378*a**2+216*a+32)
    z2=sy.solve([row.subs(a,2) for row in rows[:2]],(g,d))
    assert z2=={g:sy.Rational(5,16),d:sy.Rational(39,4)}
    print('a=2',z2,'J at a=2',sy.factor(r2.subs(z2)),flush=True)
    assert sy.expand((r2-6*Y**3*(144*Y*n-P)/n).subs(z2))==0

def middle(r,F):
    for name in ["Q","C","J"]:
        f=F[name]
        h=blocks(r,f)
        for aa,cc in [(0,0),(0,1),(1,0),(1,1)]:
            m,parts=faces(h,aa,cc)
            assert m==2+2*aa+dict(Q=0,C=cc,J=aa)[name]
        def part(aa,cc,ar,cr):
            _,u=faces(h,aa,cc)
            out=mid.val(r,sum(h[z] for z in u),ar,cr)
            print(name,aa,cc,out,flush=True)
            return out
        half=Fr(1,2)
        if name=="J":
            # includes the side a=1 and both horizontal edges
            for aa in (half,1):
                for cc in (0,1):
                    ar=a if aa==half else 1
                    z=part(aa,cc,ar,cc)
                    assert sy.expand(z+3*Y**3*ar**3*P/(4*n))==0
            continue
        c=mid.c
        q=part(half,half,a,c)
        u=part(half,1,a,1)
        v=part(1,half,1,c)
        w=part(1,1,1,1)
        if name=="Q":
            h0=part(half,0,a,0)
            h1=part(1,0,1,0)
            assert h0==q and h1==v
            for val,b,j in [(q,a,0),(u,a,mid.t**2),(v,1,4*Y**2),(w,1,4*Y**2+mid.t**2)]:
                assert sy.expand(3*val-Y**2*b*(b*d-4*b*j-4*b-16*j-4))==0
        else:
            tt=mid.t
            assert sy.expand(q.subs(d,4+4/a)-Y**2*tt*(6*a*a+14*a+8-c*c+2*c)/4)==0
            g0=(6*a*a+14*a+9)/(6*a*a+10*a)
            assert sy.cancel(u.subs(d,4+4*g0+4*(4*g0+1)/a).subs(tt**2,g0))==0
            assert sy.expand(w.subs(d,8+20*(4*Y**2+tt**2))+Y**2*tt*(16*(4*Y**2+tt**2)-29)/4)==0

if __name__=='__main__':
    r,F=allrows()
    upper(r,F)
    middle(r,F)
    print('EXACT_POLE_BOUNDS_PASS')
