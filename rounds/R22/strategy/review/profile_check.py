"""Compare exact conic, including all printed profiles, to saved M141 residues."""
from m23_conic import sol,m
import json
from collections import Counter
from pathlib import Path

def predicted(s,p):
    k=s["k0"]
    n=s["nu"]
    I=s["I2"]
    assert (4*n**2*k**2+1)%p==0
    a=(n*n-k*k*pow(4,-1,p))%p
    assert a
    out=dict(k0=k,nu=n,I2=I,T0=pow(4*n,-1,p),P1=a,P3=2*a*a%p,P5=16*a**3%p)
    vals={"I2":I,"nu":n,"nui":pow(n,-1,p)}
    for key,poly in sol.items():
        t=0
        for mono,c in poly.to_dict().items():
            a0=int(c.p)*pow(int(c.q),-1,p)
            for i,b in enumerate(mono):
                if b: a0=a0*pow(vals[m.names[i]],b,p)%p
            t+=a0
        out[key]=t%p
    return out

for file in ("c13b_other_kvar_Tconst","late/c17b_other_kvar_Tconst","late/c17b_liftfail","late/r29_k2_tc"):
    data=json.loads((Path("swarm/M141/review")/(file+".json")).read_text())
    p=data["p"]
    bad=Counter()
    surv=data["survivors"]
    seen=set()
    for s in surv:
        want=predicted(s,p)
        assert set(s)<=set(want)
        diffs=tuple(a for a,v in s.items() if v!=want[a])
        bad[diffs]+=1
        seen.add((s["k0"],s["nu"],s["I2"]))
    print(file,len(surv),"distinct parameters",len(seen),"mismatches by columns",bad)


    assert set(bad)=={()} and bad[()]==len(surv)==len(seen)
    if "other_" in file:
        assert seen=={(k,n,i) for k in range(1,p) for n in range(1,p) for i in range(p)
                      if (4*n*n*k*k+1)%p==0 and (1+k**4)%p!=0}
    if "liftfail" in file: trouble=surv
# Complete the eight inconclusive previous attempts via Hensel's lemma
# on just the quartic with k0 and I2 fixed, re-evaluating all printed profiles.
import sys
import numpy as np
from math import comb
sys.path.insert(0,str(Path("swarm/M141/lane").resolve()))
import field
p=17
q=p**4
lifted=[]
for s in trouble:
    k=s["k0"]
    n=s["nu"]
    for j in range(1,4):
        n=(n-(4*n*n*k*k+1)*pow(8*n*k*k,-1,p**(j+1)))%p**(j+1)
        assert (4*n*n*k*k+1)%p**(j+1)==0
    v=predicted(dict(s,nu=n),q)
    assert all(v[a]%p==s[a] for a in s)
    lifted.append(v)
F=field.Field(q)
assert len(trouble)==8 and max(50,len(F.nodes))*q*q<2**63
V={a:np.array([s[a] for s in lifted],dtype=np.int64) for a in lifted[0]}
xi,K,P,T=F.run(V["k0"],V["P1"],V["T0"],{a:V[a] for a in field.CONST},40)
assert not xi.any() and not T[1:42].any()
for i in range(1,41):
    sq=lambda a:sum((comb(i,j)%q)*(a[j]*a[i-j]%q) for j in range(i+1))%q
    assert not ((sq(K)+4*sq(P))%q).any() and not ((P[i+1]-sq(P))%q).any()
print("checked 8 alternate paths mod 17^4 through Hurwitz order 40, including orbit. Columns:")
print(*lifted[0])
for row in lifted: print(*row.values())
print("PASS")
