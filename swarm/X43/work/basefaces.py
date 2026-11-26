# Last updated 2026-11-26 18:34 by X43
"""Bounded-jet faces of the compactified base. Strip boundary powers before specialization."""
import sys
from math import comb
from pathlib import Path
from qslib import singular
from inputs import load_rows,digest
src=Path(sys.argv[1]); p,rows=load_rows(src)
print('SOURCE',digest(src),flush=True)
V=['a','b','s','n','m']
def face(row,mode):
    d={}
    for ((h,g),e),c in row.items():
        if mode=='inf': terms=[(-h-g,h,1)]
        if mode=='g': terms=[(g,h,1)]
        if mode=='h': terms=[(h,g,1)]
        if mode=='l': terms=[(i,h+g-i,comb(g,i)*(-8)**(g-i)) for i in range(g+1)]
        for k,j,q in terms:
            key=(k,j,e);d[key]=(d.get(key,0)+int(c)*q)%p
    d={key:c for key,c in d.items() if c}; top=min(k for k,j,e in d)
    return {(j,e):c for (k,j,e),c in d.items() if k==top},top
for mode,t0 in [('inf',5),('g',5),('h',6),('l',5)]:
    G=[]; shifts=[]; origin=[]
    for r in rows:
        f,k=face(r,mode);shifts.append(k)
        d={}
        for (j,e),c in f.items(): d[e]=(d.get(e,0)+c*pow(t0,j,p))%p
        if d.get((0,)*5,0): origin.append(len(G))
        G.append('+'.join(str(c)+''.join('*%s^%d'%(v,i) for v,i in zip(V,e) if i) for e,c in d.items() if c) or '0')
    code=f'ring r={p},({",".join(V)}),dp; ideal J={",".join(G)}; ideal G=std(J); print("FACE "+string(size(G))+" "+string(dim(G))+" "+string(vdim(G)));'
    run=singular.run(code,timeout=150,max_rss_gb=1.3)
    print(mode,'residue',t0,'shifts',shifts,'rows nonzero at zero jet',len(origin),
          'basis size, affine dimension, vdim', [l for l in run.output.splitlines() if l.startswith('FACE ')],
          'seconds',round(run.seconds,2),'ok',run.ok,run.reason,flush=True)
    if not run.ok: sys.exit(3)
