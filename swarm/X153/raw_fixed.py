from compact import *
from pole7 import build
from math import factorial
def fixed_test():
 r,F=build()
 wt=dict(x=1,**{t+str(i):i+1 for t in "PT" for i in range(13)})
 g=r.g;vv=g["T0"]
 for s,h in F.items():
    t=group(r,h,**wt);f=t[max(t)]
    print("lead",s,max(t),len(f),[(n,e) for n,e in zip(r.names,f.degrees()) if e>0],flush=True)
    if s=='N':assert max(t)==7
    for x,a in [(0,fmpq(2,3)),(1,fmpq(1))]:
        d=dict(x=x*r.one,**{j+str(i):factorial(i)*a**i*(r.one if j=="P" else vv) for j in "PT" for i in range(13)})
        h=f.compose(*(d.get(j,g[j]) for j in r.names))
        print(s,x,a,h if len(h)<18 else len(h))
        if s=='N':
            assert h==(-4096*(vv**2+1)/243 if not x else -36*vv**4-420*vv**2-384)
if __name__=='__main__':fixed_test()
