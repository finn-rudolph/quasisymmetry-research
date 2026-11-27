# Last updated 2026-11-27 14:20 by X49
"""Exact useful low-pole pivots before choosing valuation charts."""
from itertools import combinations
from raw49 import load_raw
from lower49 import rowlevel

C,G,F=load_raw()
names=list(G)
h,s,g,q,x,z,w=(G[n] for n in ("h","s","g1","k3v0","k3v1","k3v3","k4v4"))
L=[i for i,r in enumerate(F) if rowlevel(names,r)==4]
print("rows",L)
A=[]
for i in L:
 f=F[i]
 c0=f.derivative("k4v0")/s
 c1=(f.derivative("k4v1")+s*c0)/h
 cw=f.derivative("k4v4")
 A.append([c0,c1,cw])
 print(i,"(U4,V4,w)",A[-1],"short lower",str(f.subs({"k4v0":0,"k4v1":0,"k4v4":0}))[:340])
for sel in combinations(range(len(L)),3):
 a,b,c=(A[i] for i in sel)
 d=sum(a[q]*(b[(q+1)%3]*c[(q+2)%3]-b[(q+2)%3]*c[(q+1)%3]) for q in range(3))
 if d:
  print("minor",tuple(L[i] for i in sel),d.factor())
  break
else:
 print("all triple minors vanish")
# Eliminate U4,V4 using an exact constant minor.
a,b=A[0],A[2]
d=a[0]*b[1]-a[1]*b[0]
print("U4,V4 minor",d)
for i,c in zip(L,A):
 r=d*F[i]-(c[0]*b[1]-c[1]*b[0])*F[2]-(a[0]*c[1]-a[1]*c[0])*F[9]
 if r:
  print("residual",i,len(r),str(r.factor())[:500])
