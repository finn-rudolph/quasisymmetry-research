from norm_faces import *
from pathlib import Path
r0,q0,m,G,v,t=sy.symbols('R0 q0 m G v t')
def prim(src=None,verbose=True):
    if src is None:src=load(3)
    h,F=src
    h,F=signed(h,{j:f for j,f in F.items() if j!='H'})
    wt=dict(x=1,**{f'{l}{i}':i for l in ['R','q'] for i in range(9)})
    env=env0()
    env.update(x=1)
    out={}
    for j in range(9):
        env[f'R{j}']=r0*(sy.Symbol(f'r{j}') if j else 1)
        env[f'q{j}']=q0*(sy.Symbol(f'f{j}') if j else 1)
    for key,f in F.items():
        g0=group(h,f,**wt)
        w=max(g0)
        s=coeff(h,g0[w],env)
        s=sy.expand(s).subs(r0*q0,k*k*g)
        s=fac(s)
        out[key]=s
        if verbose:
            print(key,w,s,flush=True)
            print('next',key,w-1,len(g0[w-1]),flush=True)
    return h,F,out
def main():
    h,F,out=prim()
if __name__=='__main__':main()
