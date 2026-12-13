from top_inf import *
from fast_faces import AxisRing
from indicial import fac
from math import factorial
def signed(r,F):
    t=AxisRing(["J","ki","ni","k","nu","x"]+[f"R{i}" for i in range(9)]+[f"q{i}" for i in range(9)])
    e=t.g
    t.rules=[e["J"]**2+1]
    env=dict(e)
    for i in range(9):
        env[f'P{i}']=(e[f'R{i}']+e[f'q{i}'])/2
        env[f'T{i}']=e['J']*(e[f'q{i}']-e[f'R{i}'])/2
    send=[]
    for j,name in enumerate(r.names):
        if name not in env:
            assert all(z.degrees()[j]<=0 for z in F.values())
            send.append(t.zero)
        else:send.append(env[name])
    return t,{name:t.red(f.compose(*send)) for name,f in F.items()}
def sw(a=2,fin=0):
    return dict(x=a,k=1-fin,ki=fin-1,**{f'R{i}':(i+1)*a for i in range(9)},**{f'q{i}':2-2*fin+(i-1)*a for i in range(9)})
def signval(t,p,fin=0):
    env=env0(t)
    k=sy.Symbol('k')
    env['J']=J
    env.update(x=1 if fin else 2*Y)
    if fin:env.update(k=k,ki=1/k)
    R=sy.S(2) if fin else 6*Y
    q=g*(k**2 if fin else 1)/R
    for i in range(9):
        env[f'R{i}']=R
        env[f'q{i}']=q
        R*=(i+1)*(1 if fin else 2*Y)
        q*=i-1 if fin else 2*i*Y
    return coeff(t,p,env)
def calc(j=2):
    r,F=load(j)
    del F['H']
    t,P=signed(r,F)
    for fin in [1,0]:
        print("finite",fin,flush=True)
        for key,p in P.items():
            w=group(t,p,**sw(1 if fin else 2,fin))
            h=w[max(w)]
            y=signval(t,h,fin)
            print(key,"weight",max(w),len(h),fac(y),flush=True)
            if fin:
                k,B=sy.symbols("k b11")
                y=fac(y.subs({g:-sy.Rational(10,57),d:sy.Rational(1,19),B:J*(sy.Rational(185,228)*k**2-I**2)/3}))
            else:
                c03,c21,B,b02,b20=sy.symbols("c03 c21 b11 b02 b20")
                q=(12*b02-12*b20-sy.Rational(39,4)+2)*B
                y=fac(y.subs({g:sy.Rational(5,16),d:sy.Rational(39,4),c03:c21+(q-144*n*Y)/4}))
            print("after E",y,flush=True)
if __name__=='__main__':calc(*map(int,sys.argv[1:]))
