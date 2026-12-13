"""High-curvature unbounded tilt with speed exponent a>1."""
from fractions import Fraction as Fr
from reduced import speed,reduce,step
from zero_norm import coeff,sy,J,n
from jet import group
from swarm.X87.boozer import AxisRing

Y,a,t,d,g=sy.symbols("Y a t d g")
def allrows():
    r,raw=speed.raw()
    F=reduce(r,raw)
    F["J"]=step(r,F)
    F.pop("H")
    e=r.g
    F["J0"]=F["J"].compose(*[e[z] if z!="c03" else e["c21"]+e["b11"]*(10*e["b02"]-8*e["b20"]+e["pp"])/4 for z in r.names])
    return r,F
def sign(r,F):
    t=AxisRing(["J","ki","ni","k","nu","x"]+[f"R{i}" for i in range(4)]+[f"q{i}" for i in range(4)])
    e=t.g
    t.rules=[e["J"]**2+1]
    env=dict(e)
    for i in range(4):
        env[f'P{i}']=(e[f'R{i}']+e[f'q{i}'])/2
        env[f'T{i}']=e['J']*(e[f'q{i}']-e[f'R{i}'])/2
    send=[]
    for j,name in enumerate(r.names):
        if name not in env:
            assert all(z.degrees()[j]<=0 for z in F.values())
            send.append(t.zero)
        else:send.append(env[name])
    return t,{name:t.red(f.compose(*send)) for name,f in F.items()}

def weights(x):
    return dict(k=1,ki=-1,x=x,**{f'R{i}':x+i*x for i in range(4)},**{f'q{i}':2-x+i*x for i in range(4)})
def value(t,p,alpha=a):
    env=dict(k=1,ki=1,J=J,x=alpha*Y,nu=n,ni=1/n,pp=2+2*sy.Symbol("b02")-4*sy.Symbol("b20")-d)
    R=2*(alpha+1)*Y
    q=g/R
    for i in range(4):
        env[f'R{i}']=R
        env[f'q{i}']=q
        R*=(i+1)*alpha*Y
        q*=(2-alpha+i*alpha)*Y
    return coeff(t,p,env)

def main():
    t,F=sign(*allrows())
    for name,f in F.items():
        print(name,len(f),flush=True)
        for b in (1,Fr(3,2),2):
            w=group(t,f,**weights(b))
            s=max(w)
            h=w[s]
            print(b,s,len(h),value(t,h,a if b==Fr(3,2) else b) if b>1 and len(h)<120 else "...",flush=True)
if __name__=='__main__':main()
