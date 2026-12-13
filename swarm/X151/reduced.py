"""Eliminate the k^4 terms of homogeneous lower rows without discarding tails."""
import speed
from jet import group
from flint import fmpq

def reduce(r,rows):
    g=r.g
    Q=rows["Q2"]; n=r.nu; ni=r.ni;k=r.k;ki=r.ki;x=g["x"];p=g["P0"];T=g["T0"]
    q1=r.D(Q)
    q2=r.D(q1)
    C=r.red(rows["C32"]-k**2*ni*(q2+x*q1-5*(x*x+n*n)*Q)/8)
    H=r.red(rows["H"]-(ki**2/4+fmpq(3,4)*ni**2*k**2*x**2-fmpq(7,2)*ni*T-fmpq(3,2)*ni*g["I2"]+k**2/2)*q2)
    forms=speed.prepare(r,rows,3)
    HH=speed.basic_reduce(r,H,forms,4)
    return dict(Q=Q,C=C,H=HH)

def main():
    r,rows=speed.raw()
    F=reduce(r,rows)
    for name,f in F.items():
        print(name,len(f),flush=True)
        for j,p in group(r,f,k=1,ki=-1).items():
            if j>=2:print(j,len(p),p if len(p)<85 else '...',flush=True)
        if name=='H':
            for key in ("P3","T3"):print(key,f.derivative(r.idx[key]),flush=True)
if __name__=='__main__':main()
def step(r,F):
    g=r.g
    n=r.nu; ni=r.ni;k=r.k;ki=r.ki;x=g["x"];p=g["P0"];T=g["T0"];I=g["I2"];h=ki**2
    Q,C,H=F["Q"],F["C"],F["H"]
    V=h*(-10*x-16*p/3)+ni**2*x*(4*g["b02"]+2*g["pp"])+ni*(80*x*T/3+8*x*I+16*p*T+8*p*I-16*g["T1"]+2*g["b11"])
    U=14*h*h*n-16*h*T-4*h*I-2*n
    j=r.red(H-fmpq(3,8)*V*r.D(Q)-U*C)
    for a in ["P","T"]:assert j.derivative(r.idx[a+"3"])==4*h*g[a+"1"]
    j=speed.basic_reduce(r,j,speed.prepare(r,F if "Q2" in F else {"Q2":Q},3),2)
    return j

def lift(r,f,t,p,T,deg=4):
    env=dict(t.g)
    env['pi']=t.zero
    assert f.degrees()[r.idx["pi"]]<=0
    for name,q in zip(("P","T"),(p,T)):
        for j in range(13):
            if j>deg:
                assert f.degrees()[r.idx[f'{name}{j}']]<=0
                env[f'{name}{j}']=t.zero
            else:
                env[f'{name}{j}']=q
                if j<deg:q=t.D(q)
    return t.red(f.compose(*[env[a] for a in r.names]))
def to_cone():
    import cone
    r,rows=speed.raw()
    F=reduce(r,rows)
    F['J']=step(r,F)
    t,G=cone.cone()
    image={name:lift(r,f,t,t.g["p"],t.g["T"]) for name,f in F.items()}
    assert image["Q"]==G["Q2"] and image["C"]==G["C"]
    return t,image
