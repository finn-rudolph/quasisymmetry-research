"""Weights for proving algebraicity of X and comparing X >> p."""
from Gscaled import *
from polar import derive
def check():
 r,F=derive()
 for i,j in [(2,4),(2,3),(1,2)]:
    d=dict(x=1,a=1,b=i,b1=j)
    print('degree case',i,j,flush=True)
    for k,h in F.items():
        if k not in ('A','B','R'):continue
        t=group(r,h,**d)
        for u,f in sorted(t.items(),reverse=True)[:2]:
            print(k,u,len(f),f if len(f)<27 else '-',flush=True)
 a,P=build()
 h,Q=signed(a,P)
 for k,f in Q.items():
    deg=group(h,f,x=1,**{t+str(i):i for t in ['R','q'] for i in range(9)})
    print('max',k,max(deg),flush=True)
if __name__=='__main__':check()
