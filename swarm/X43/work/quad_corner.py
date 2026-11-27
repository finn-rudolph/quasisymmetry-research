# Last updated 2026-11-27 02:24 by X43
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
code+='ideal Full=quotient(G,ideal(T));ideal B=Full+ideal(72*h0^2-162*h0*g0+59*g0^2);'
code+='ideal Graph=std(ideal(T,Z,Q,72*h0^2-162*h0*g0+59*g0^2,643*g0*Up-288*h0+41*g0,413449*g0^2*Vp-261792*h0+752928*g0,zg*h0*g0*(8*h0+g0)-1));'
code+='print("GRAPH_CONTAINS "+string(size(reduce(Full,Graph))==0));'
code+='ideal Locus=std(quotient(Full,Graph)+Graph);print("GRAPH_LOCAL "+string(reduce(1,Locus)==0));'
code+='ring R=(65521,g0),(zg,Up,Vp,Q,T,Z,h0),lp;option(redSB);ideal C=std(imap(r,B));'
code+='print("DIM "+string(dim(C)));print("LENGTH "+string(vdim(C)));print("BASIS "+string(C));'
code+=f'ring Rg=65521,({names},z6),dp;option(redSB);ideal B=imap(r,B);'
code+='poly slope=72*h0^2-162*h0*g0+59*g0^2;'
code+='poly cubic=3642*h0^3-20026*h0^2*g0+h0*g0^2+6370*h0-9555*g0;'
code+='poly inv=z6*(g0-h0)*cubic*(7279*h0+g0)-1;'
code+='ideal C=std(B+ideal(inv));'
code+='ideal L=std(ideal(T,Z,Q,slope,643*g0*Up-288*h0+41*g0,413449*g0^2*Vp-261792*h0+752928*g0,zg*h0*g0*(8*h0+g0)-1,inv));'
code+='print("GRAPH "+string(size(reduce(C,L))==0 && size(reduce(L,C))==0));'
r=singular.run(code,timeout=90,max_rss_gb=1.8)
print(digest(src),r.ok,r.reason,round(r.seconds,1),r.peak_rss_kb)
print('\n'.join(x for x in r.output.splitlines() if x.startswith(('DIM','LENGTH','BASIS','GRAPH'))))
if not r.ok:print(r.output[-350:]);sys.exit(3)
