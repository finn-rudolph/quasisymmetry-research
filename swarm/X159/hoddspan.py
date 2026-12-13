"""Higher support columns for d=-3/4."""
from hoddjet import *
def aux(n):
    y,p,w,t=sp.symbols('y pp ww tt')
    f={y:(-2+y/8)*y,p:(-6+y/8)*p+48*t,w:(-5+y/8)*w+32*p/3,t:(-7+y/8)*t}
    r,N=-3*w/4,-16*p/15
    z=[]
    def D(h):return sp.expand(sum(sp.diff(h,k)*v for k,v in f.items()))
    for _ in range(n):
        for h in [r,N]:z.append([h.diff(k).subs(y,1) for k in (p,t)])
        r,N=D(r),D(N)
    return sp.Matrix(z)
