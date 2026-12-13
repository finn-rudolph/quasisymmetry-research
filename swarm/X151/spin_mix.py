"""Tests comparing necessary profiles at two kinds of infinity."""
from spin_quad import *
from infty_series import Infinity,load
n,I,c30,c12,b20,b02,j2,R,C,H,L=s.symbols("nu I2 c30 c12 b20 b02 j2 R C H L")
def first_tilt(src,j):
    a=Infinity(j,2,src)
    a.replace(dict(b11=a.zero))
    val=a.pivot(a.evaluate(0)["M"],"c30")
    env=dict(ni=1/n,b02=b20+E,j2=n*H,I2=W/n)
    from zero_norm import coeff
    m0=s.factor(coeff(a,val,env)-c12)
    print(j,"c30-c12",m0,flush=True)
    return m0,s.sympify(str(a.D))
def run(src=None):
    if src is None:src=load(2)
    for j in [0,1,2]:
        print("tilt",j,flush=True)
        a,d0=first_tilt(src,j)
        for k in [0,1,2,3]:
            su,w0,h=sub(k)
            gg=su[c]/16 if k<2 else None
            shift=(58*gg**2+8*gg+1)/6 if k<2 else (rat(7,2) if k==2 else rat(1849,16384))
            q=s.factor((a.subs(H,h).subs(E,su[E])-shift).subs(d,d0))
            if k<2:
                eq=s.factor(su[d]-d0)
                print(k,'gcd',s.factor(s.gcd(eq.as_numer_denom()[0],q.as_numer_denom()[0])),flush=True)
            else:print(k,q,flush=True)
    for k in range(4):
        su,_,h=sub(k)
        gg=su[c]/16 if k<2 else None
        shift=(58*gg**2+8*gg+1)/6 if k<2 else (rat(7,2) if k==2 else rat(1849,16384))
        d0=s.factor(12*su[E]+7)
        q=s.factor(-h/5-d**2/120-d/10+rat(13,40)-shift).subs(d,d0)
        if k<2:
            eq=s.factor(su[d]-d0)
            print('fast',k,'gcd',s.factor(s.gcd(eq.as_numer_denom()[0],q.as_numer_denom()[0])),flush=True)
        else:print('fast',k,'d',d0,s.factor(q),flush=True)
if __name__=='__main__':run()
