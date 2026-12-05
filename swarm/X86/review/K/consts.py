"""Referee check: constant (weight-0) entries of the rows, with kappa free, on the finite-forcing strata."""
import sys
sys.path.insert(0, "swarm/X86")
from affine_graph import Scalars, tables, sym
fams={"U0":{"r":-1},"V0":{"h":-1},"second":{"h":"-r/(4*r+1)"},"first":{"h":"(r+1)/(3*r-1)"},"free":{}}
keys=("W30","W31","H30","J","I","B","DW30","DW31","DH30","H41","H42")
for name,sub in fams.items():
    sc=Scalars(sub)
    t=tables("review",1,sc,keys)
    for k in keys:
        c0=t[k].get((0,0,0))
        print(name,k,"const",sym(c0) if c0 is not None else 0, "A-coeff at n=z=0", sym(t[k][(0,0,1)]) if (0,0,1) in t[k] else 0, flush=True)
print("complete")
