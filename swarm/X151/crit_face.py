from crit_ring import *
from fractions import Fraction as Fr
R=sy.Rational
x,D,u,p,T,s,h,w,w1,w2,d,f,B,k,n,c,I=sy.symbols('x D t p T s h w w1 w2 d f b11 k n c I2')
def leading(r,F,b=1,a=1,opts=None):
    ww=dict(T=1,k=1,ki=-1,p=1,m=-2,x=b,w=a,w1=a+max(1,b),w2=2*a+1 if a>=max(b,1) and a+1>=2*b else a+2*max(b,1))
    if opts is not None:ww.update(opts)
    env=dict(m=-4,ki=1,k=1,nu=n,ni=1/n)
    for name,z in F.items():
        parts=group(r,z,**ww)
        wt=max(parts)
        print(name,wt,len(parts[wt]),str(coeff(r,parts[wt],env))[:1600],flush=True)
if __name__=='__main__':
    r,F=load_free()
    for b,a in [(1,1),(0,1),(2,2),(2,4),(1,3),(0,2),(2,3)]:
        print("b,a",b,a)
        leading(r,F,b,a)
