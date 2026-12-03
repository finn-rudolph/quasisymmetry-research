"""Characteristic-zero ideal of the generic d->infinity faces at y=0."""
from pathlib import Path
import sys

from proj6_one_position import face,at_r,to_expr
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from qslib import singular
import sympy as s

rows=['L4_W11','L4_H03','L4_H30','L5_W12','L5_W21']
polys=[]
for k in rows:
    top,group=face(k)
    assert len(group)==1
    f=to_expr(at_r(next(iter(group.values())),0))
    polys.append(f)
variables=sorted({str(v) for f in polys for v in f.free_symbols})
print('variables',variables,'equations',rows,flush=True)
src=singular.ring(0,variables)+'\n'+singular.ideal(polys,variables=variables,char=0)+'\n'
src+='option(redSB); ideal G=std(I);\n'+singular.emit('basis','G')+'\n'
src+='if(G[1]==1){ideal U=1; matrix L=lift(I,U); matrix Z=matrix(I)*L-matrix(U);'+singular.emit('identity_error','size(ideal(Z))')+'}\n'
rt=singular.run(src,timeout=200,max_rss_gb=2)
print(rt.summary(),rt.values,rt.error_lines,flush=True)
if not rt.ok:raise SystemExit(3)
assert rt.values=={'basis':'1','identity_error':'0'},rt.values
