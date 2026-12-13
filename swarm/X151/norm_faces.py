"""Principal isotropic faces at fixed generic k as p tends to infinity."""
from top_inf import load
from pole7 import signed,group,coeff,fac,J,sy,rat
from functools import lru_cache
k,n,d,g,w,a,y,z=sy.symbols('k n d g w a y z')
def parts(src=None,num=2):
    if src is None:src=load(num)
    r,F=src
    r,F=signed(r,{j:f for j,f in F.items() if j!='H'})
    wt=dict(x=1,**{f'R{j}':j+1 for j in range(9)},**{f'q{j}':j-1 for j in range(9)})
    out={}
    for name,f in F.items():
        h=group(r,f,**wt)
        v=h[max(h)]
        out[name]=v
    return r,out
def env0():
    return dict(k=k,ki=1/k,nu=n,ni=1/n,x=y,J=J,pp=2-4*sy.Symbol("b20")+2*sy.Symbol("b02")-d)
def convert(r,H):
    I,B=sy.symbols("I2 b11")
    env=env0()
    for j in range(9):
        env[f'R{j}']=2*sy.Symbol(f'r{j}') if j else 2
        env[f'q{j}']=sy.Symbol(f'f{j}')*k**2/2 if j else k**2*g/2
    out={}
    for a,f in H.items():
        h=coeff(r,f,env)
        h=sy.expand(h).subs(I**2,z*k*k+3*J*B)
        q=fac(h)
        out[a]=q
    return out
def main():
    r,H=parts(num=3)
    for a,h in H.items():
        print(a,len(h),'top',[(k,j) for k,j in zip(r.names,h.degrees()) if j],flush=True)
    for a,f in convert(r,H).items():
        print(a,len(str(f)),f,flush=True)
if __name__=='__main__':main()
