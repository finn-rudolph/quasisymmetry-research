"""Eliminate H then T in the axial round Jordan chart by univariate resultants."""

from itertools import combinations
from mixed_reduced import universal
import argparse

pa=argparse.ArgumentParser()
pa.add_argument("--p",type=int,default=40009)
pa.add_argument("--n",type=int,default=7)
pa.add_argument("--first",type=int,default=6)
pa.add_argument("--second",type=int,default=0)
pa.add_argument("--factor",action="store_true")
args=pa.parse_args()
names,rows,guard=universal("axial",args.n,args.p)
F=[f for _,_,_,f in rows]
ctx=F[0].context()
t,g,h=ctx.gens()
print("initial",[(m,k,j,f.degrees()) for m,k,j,f in rows],flush=True)
B=[]
for i,j in combinations(range(len(F)),2):
    if len(B)>=args.first:break
    res=F[i].resultant(F[j],"h")
    if not res:continue
    pref=res.term_content()
    res=res//pref
    print("H elim",i,j,"content",pref.degrees(),"size",len(res),"degrees",res.degrees(),flush=True)
    if args.factor:
        print("factored",[(len(f),f.degrees(),e,str(f) if len(f)<8 else "") for f,e in res.factor()[1]],flush=True)
    B.append(res)
G=None
for k,(i,j) in enumerate(combinations(range(len(B)),2)):
    if k>=args.second:break
    res=B[i].resultant(B[j],"t")
    if not res:print("zero",i,j,flush=True);continue
    pref=res.term_content()
    res=res//pref
    G=res if G is None else G.gcd(res)
    print("T elim",i,j,"content",pref.degrees(),"degrees",res.degrees(),"gcd",G.degrees(),flush=True)
    if not G.degrees()[1]:
        print("PASS: unit with g,T nonzero over characteristic",args.p,flush=True)
        break
if G is not None and 0<G.degrees()[1]<100:
    print("survivors",[(str(f) if len(f)<16 else f.degrees(),ex) for f,ex in G.factor()[1]],flush=True)
