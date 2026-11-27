# Last updated 2026-11-27 02:15 by X43
"""Test characteristic-zero lifts of the nilpotent rt corner on the homogeneous quadratic."""
import sys
from pathlib import Path

from qslib import singular
from inputs import load_rows, spec, toric_setup, toric_transform, digest

src=Path(sys.argv[1]); char,rows=load_rows(src); assert char==0
names,boundary,matrix=toric_setup(spec('rtT'))
assert names==['T','Z','Up','Vp','Q']
transformed=toric_transform(rows,names,boundary,matrix,2,['T'])
# Set Q=Z=0 in the thin rows and specialize g=6 after exact transformation.
# The thin fibre formulas give candidates for the support. The square test is a sufficient lift probe.
inputs=[]
for row in transformed:
    pol=[]
    for ((ht,gg),t,z,u,v,q),c in row.items():
        if z or q:
            continue
        value=c*6**gg
        pol.append(str(value)+''.join(f'*{x}^{k}' for x,k in zip(['h','T','Up','Vp'],[ht,t,u,v]) if k))
    inputs.append('+'.join(pol) if pol else '0')
for p in [65521,0]:
    main=f'ring S=({p},h),(T,Up,Vp),dp;minpoly=2h^2-27h+59;option(redSB);'
    main+=f'ideal I={",".join(inputs)};ideal G=std(I+ideal(T));'
    main+='print("THIN "+string(dim(G))+" "+string(vdim(G)));print("G "+string(G));'
    main+='ideal N=std(I+ideal(T^2));print("SQUARE "+string(dim(N))+" "+string(vdim(N)));ideal B=std(quotient(N,ideal(T)));print("CORNER "+string(B));'
    r=singular.run(main,timeout=90,max_rss_gb=1.8)
    print('PROBE',p,digest(src),r.ok,r.reason,round(r.seconds,2),[v[:800] for v in r.output.splitlines() if v.startswith(('THIN','SQUARE','G ','CORNER'))],flush=True)
    if not r.ok:print(r.output[-300:]);sys.exit(3)
