from lcomb import Reduced
import sympy as s
def convert(r,z,env=None):
    h=env.copy() if env else {}
    out=0
    for m,c in z.to_dict().items():
        r0=s.Rational(str(c))
        for j,k in enumerate(m):
            if k:r0*=h.get(r.names[j],s.Symbol(r.names[j]))**k
        out+=r0
    return out
def head(r,z,**wt):
    return next(iter(r.group(z,**wt).values()))
w,G,x,y,e,m,h,U,a,v,t=s.symbols('w G x y e m h U a v t')
env=dict(r=1/w,iG=1/G,K=w,ie=1/e,p0=x,t0=y,H04=v)
def fq(r,z):
    b=s.I*w**2*e**2/(8*G)-w*e*h/2
    z=convert(r,head(r,z,m=1,H=1,A=2),dict(env,H=h,A=b,m=s.Integer(1)))
    z=s.factor(z.subs(h,t*w*e/(4*G)),extension=s.I)
    return z
if __name__=='__main__':
    r=Reduced(full=True)
    for name,z in [('B',r.B),*r.rel.items()]:
        print(name,fq(r,z))
