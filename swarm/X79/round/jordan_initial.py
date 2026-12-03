"""First necessary polynomial as a linear equation in S1 and the singular coefficient locus."""
from tilted_jordan import universal,EVENNAMES
ctx,res=universal(6,0,lambda *v:None)
ell,h,v,s,t,g=ctx.gens()
f=res[0][-1]
lc=f.derivative(3)
print('coefficient of S1 factored =',lc.factor(),flush=True)
b=f.subs({3:0})
print('coefficient degrees in h,V0 of [S1]=0 term',b.degrees(),flush=True)
for r in range(4):
    for k in range(3):
        z=b.derivative(1) if r else b
        for _ in range(r-1 if r else 0):z=z.derivative(1)
        for _ in range(k):z=z.derivative(2)
        z=z.subs({1:0,2:0})
        if r+k>=2 and z:
            print('h,V0 derivative',r,k,z.factor(),flush=True)
