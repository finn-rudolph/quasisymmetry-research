# Last updated 2026-11-27 02:15 by X43
"""Read the generic homogeneous-quadratic rtT support from the verified order-one basis."""
from pathlib import Path
import sys

from qslib import msolve,singular
from inputs import digest

src=Path(sys.argv[1]); data=msolve.parse_input(src.read_text()); assert data.report.ok
ans=msolve.read_answer(str(src)+'.out','g2'); assert ans.ok
p=data.char; variables=list(data.variables); names=','.join(variables)
assert set(variables)=={'T','Z','Up','Vp','Q','zg','h0','g0'}
code=f'ring r={p},({names}),dp;ideal G={",".join(ans.basis)};attrib(G,"isSB",1);'
code+='ideal B=quotient(G,ideal(T))+ideal(72*h0^2-162*h0*g0+59*g0^2);'
code+='ring R=(65521,g0),(zg,Up,Vp,Q,T,Z,h0),lp;option(redSB);ideal C=std(imap(r,B));'
code+='print("DIM "+string(dim(C)));print("LENGTH "+string(vdim(C)));print("BASIS "+string(C));'
r=singular.run(code,timeout=90,max_rss_gb=1.8)
print(digest(src),r.ok,r.reason,round(r.seconds,1),r.peak_rss_kb)
print('\n'.join(x for x in r.output.splitlines() if x.startswith(('DIM','LENGTH','BASIS'))))
if not r.ok:print(r.output[-350:]);sys.exit(3)
