"""Check the round rotational recurrence in the unshifted cylindrical equations over Q."""
from fractions import Fraction as Q
from rotation_round import build
from jordan import Poly,mon,compose,inverse_radius

def main():
    n=9
    _,rows,state=build(n,0,return_state=True)
    h,g,j,v,k,s=point=(Q(1),Q(4),Q(1),Q(-35,34),Q(3),Q(-2));d=Q(2)
    assert (g*h+2*j)**2+(g*(h*h+8)-2*h*j)*(1+2*v)==0
    def ev(z):
        value=Q(0)
        for e,c in z.num.terms():
            coef=Q(int(c.p),int(c.q))
            for x,degree in zip(point,e):coef*=x**int(degree)
            value+=coef
        return value/(h*h+4)**z.den
    Poly.scalar=staticmethod(Q);Poly.degree=n
    def pp(v):return Poly({k:ev(x) for k,x in v.items() if ev(x)})
    w,A,Z=map(pp,state[:3]);Sp,Vp=[[ev(x) for x in v] for v in state[3:]]
    R=1+mon(1,1);Ri=inverse_radius();y=mon(1,0,1)
    ap=A-R;zp=Z+y
    q,r=w.dx(),w.dy();a,b=ap.dx(),zp.dy();mix=ap.dy()+zp.dx();U=compose(Sp,w)-compose(Vp,w)
    gs=w.dx().dx()+w.dy().dy()-Ri*q+U*(1+g*(q*q+r*r))+R*R*compose(Vp,w)
    div=ap.dx()+ap*Ri+1+zp.dy()
    def upto(v,level):return {k:x for k,x in v.items() if sum(k)<=level and x}
    assert not upto(gs,n-2) and not upto(div,n-2)
    tx=(q*mix-2*r*a)*Ri;ty=(-r*mix+2*q*b)*Ri
    eta=Poly({(i+1,j):u/(i+1) for (i,j),u in tx.items() if i+j<n})+Poly({(0,j+1):u/(j+1) for (i,j),u in ty.items() if i==0 and j<n})
    # d R eta is the physical toroidal component at angle zero;
    # its angular derivative is R. Compute all three contractions there.
    E1=2*d*r*a+d*R*eta.dx()-d*q*mix
    E2=g*R*(r*eta.dx()-q*eta.dy())+2*(ap*Ri+1)
    E3=d*r*mix+d*R*eta.dy()-2*d*q*b
    assert not upto(E1,n-2)
    assert not upto(E2+q*d*E3,n-2)
    curl=((E1*Ri).dy()-(E3*Ri).dx())*Q(-1,d)
    truth=tx.dy()-ty.dx();assert not upto(curl-truth,n-2)
    calc=[]
    for m in range(3,n+1):
        c=curl.hom(m-2)
        assert not c.get((m-2,0)) and not c.get((m-3,1))
        res=c.dx().dx()+c.dy().dy()
        slots=([0] if m==4 else list(range(m-5)) if m>=6 else [])
        calc.extend(res.get((i,m-4-i),Q(0)) for i in slots)
    assert [ev(z) for z in rows]==calc
    assert not calc[0] and calc[1]
    print('PASS: raw divergence and GS through degree 7, all 11 projected twist constraints match the three physical strain contractions; first incompatible flux degree is 6.')
if __name__=='__main__':main()
