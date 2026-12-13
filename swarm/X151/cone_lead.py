"""At generic k and p infinity for G=g k^2.
Signed R=p+iT, q=G/R. Take p=1, x=y.
"""
from fast_faces import *
y,z,L=sy.symbols("y z L")
def leading(r,F):
    k=sy.Symbol("k")
    env=dict(J=J,x=y,nu=n,ni=1/n,k=k,ki=1/k)
    w=3*y-L*y*y-2*z*y
    wt=dict(x=1)
    def de(f):
        return sy.expand(y*(y-w)*f.diff(y)-2*(1-y)*z*f.diff(z))
    R,q=sy.S(2),sy.S.Half
    for j in range(4):
        env[f'R{j}']=R
        env[f'q{j}']=q*g*k**2
        wt[f'R{j}']=1+j
        wt[f'q{j}']=-1+j
        R,q=sy.expand(de(R)+(1+j)*w*R),sy.expand(de(q)+((j-1)*w+2*(1-y))*q)
    def co(f):
        out=0
        for mon,h in f.to_dict().items():
            term=sy.Rational(int(h.p),int(h.q))
            for i,e in enumerate(mon):
                if e:term*=env.get(r.names[i],sy.Symbol(r.names[i]))**int(e)
            out+=term
        return sy.expand(out)
    I,B,h20,h02,pp=sy.symbols("I2 b11 b20 b02 pp")
    p=[]
    for i,name in enumerate(("Q","C","J")):
        h=group(r,F[name],**wt)
        assert max(h)==i+2
        v=co(h[max(h)])
        v=v.subs({pp:2+2*h02-4*h20-2*(4*g+1)*L+12*g})
        v=sy.expand(v).subs(I**2,(4*g+1)*k**2*z+3*J*B)
        v=sy.expand(v/(J*k**2 if i==1 else 1))
        print("free",sorted(v.free_symbols,key=str),flush=True)
        v=sy.factor(v.xreplace({sy.I:sy.Symbol("im")})).subs(sy.Symbol("im"),sy.I)
        print(name,v,flush=True)
        p.append(v)
    return p
if __name__=='__main__':leading(*sign(*allrows()))
