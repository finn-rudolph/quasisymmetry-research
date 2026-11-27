# Last updated 2026-11-26 23:49 by X47
"""Compute the generic boundary and its multiplicities for the normalized native plane."""
import sys
from scaled import scale,polynomials
from qslib import singular
_,_,ps=polynomials(sys.argv[1])
_,qs=scale(ps)
rows=[f.subs({'t':0}) for f in qs[:-1]]
sc=[singular.ring(0,['u','v'],params=['z']), 'option(redSB);', singular.ideal(rows),
    'ideal B=std(I);', singular.emit('dim','vdim(B)'),singular.emit('basis','string(B)')]
ans=singular.run('\n'.join(sc),cores='4-7',timeout=70,max_rss_gb=2.5)
print(ans.summary(),ans.values if ans.ok else ans.reason)
if not ans.ok: raise SystemExit(3)
