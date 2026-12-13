from top_inf import *
from indicial import fac
r,g,B,u,v=sy.symbols('r g B u v')
def weight():
    return dict(k=1,ki=-1,**{f"T{i}":1 for i in range(10)})
def spin_env(rng):
    env=env0(rng)
    env.update(x=J*n,b11=B,b02=sy.Symbol('b20')+sy.S.Half+r+J*B+(1+4*r)*g)
    env['pp']=env['pp'].subs('b02',env['b02'])
    for j in range(10):
        env[f'P{j}']=J*n*(1+r) if j==0 else 0
        env[f'T{j}']=t*(J*n*r)**j
    return env
def simplify(f):
    f=sy.expand(f)
    return fac(sy.rem(f,t**2-g,t))
def main(num=3):
    rng,F=load(num)
    env=spin_env(rng)
    for name,f in F.items():
        if name=='H':continue
        p=group(rng,f,**weight())
        print(name,[(j,len(h)) for j,h in p.items()][:5],flush=True)
        for j,h in list(p.items())[:3]:
            if len(h)>250:break
            z=simplify(coeff(rng,h,env))
            print(j,z,flush=True)
            if z!=0:print("r=-1",fac(z.subs(r,-1)),flush=True)
        if name in ('M','C43'):
            print(str(p[max(p)])[:400],flush=True)
if __name__=='__main__':main()
