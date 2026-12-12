"""Uniform checks for the continued energy root and other quadratic modes."""
from flint import arb,ctx
from pole import box,check
from radial import WV

def uniform():
    ctx.prec=128
    e=arb(1)/40
    n=2048
    def sign(U,eps):
        dx=arb(U)/n
        w=arb(0)
        for i in range(n):
            x=box(dx*i,dx*(i+1))
            y=x*(1+eps*(x-U))**2
            w+=dx*((y-2)/(1+y)**2)
        return w
    bands=[box(-e*(i+1)/64,-e*i/64) for i in range(64)]
    u=max(sign(8,z).upper() for z in bands)
    v=min(sign(18,z).lower() for z in bands)
    print("2E signs at U=8,18",u.str(6),v.str(6))
    check(u<0 and v>0,"stress bracket")
    def test(x,U,e):
        b=1+e*(x-U)
        if not (1/2<b<2):
            return False
        if not WV(1,2,x,b,e)>0:
            return False
        df=-2*x*b*(b+2*x*e)/(1+x*b*b)
        V=4-4*b*b-4*e*x*b-2*b*b*df
        return 1-2*df+x*V>0
    def certify(a,b,c,d,g,h,depth):
        U=box(a,b)
        eps=box(c,d)
        x=U*box(g,h)
        if test(x,U,eps):
            return 1
        check(depth<36,("potential",U,eps,x))
        if depth%3==0:
            return certify(a,b,c,d,g,(g+h)/2,depth+1)+certify(a,b,c,d,(g+h)/2,h,depth+1)
        if depth%3==1:
            return certify(a,b,c,(c+d)/2,g,h,depth+1)+certify(a,b,(c+d)/2,d,g,h,depth+1)
        return certify(a,(a+b)/2,c,d,g,h,depth+1)+certify((a+b)/2,b,c,d,g,h,depth+1)
    print("wave potential and j=0 barrier boxes",certify(arb(8),arb(18),-arb(1)/100,arb(0),arb(0),arb(1),0))
    for left,right,up in [(40,42,10),(42,46,arb(21)/2),(46,52,11),(52,65,arb(47)/4),(65,100,13)]:
        a,b=-arb(1)/left,-arb(1)/right
        upper=min(sign(up,box(a+(b-a)*i/32,a+(b-a)*(i+1)/32)).lower() for i in range(32))
        check(upper>0,("upper bracket",left,right,upper))
        print(left,right,"top energy bound",upper.str(6),"boxes",certify(arb(8),arb(up),a,b,arb(0),arb(1),0))
    print("PASS")

if __name__=='__main__':
    uniform()
