# Last updated 2026-11-27 14:37 by X49
"""Does the squeezed h=0 system give a unit graph through all 30 centres?"""
from flint import fmpq
from raw49 import load_raw
from scaled49 import load_partial
from sixrank49 import eval_grad,mod,parse_shape
from z8elim49 import charts,elim
from lower49 import level

C,G,_=load_raw()
F=elim(C,G,charts(C,G,load_partial(C,G,6)))
n=[name for name in G if 0<level(name)<6]+["g1","ig"]
P,root=parse_shape("z8",n)
pt={n:root[n] for n in ("g1","k3v0","k4v1")}
f=[q.subs({"k3v3":fmpq(1,8)}) for q in F]
zero=C.constant(0)
eval_grad(G,f,[(zero,zero)]*len(f),"z8",P,pt,True)
print("all reduced exact h=0 rows vanish at the 30 centres",flush=True)
Hp=mod(P)
_,J=eval_grad(G,f,[(zero,zero)]*len(f),"z8",Hp,{k:mod(v) for k,v in pt.items()},False)
(a,b,c),(d,e,f),(g,h,i)=[r[2:] for r in J]
det=(a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g))%Hp
print("reduced h=0 normal determinant gcd degree",det.gcd(Hp).degree(),flush=True)
