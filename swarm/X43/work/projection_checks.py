# Last updated 2026-11-26 18:42 by X43
"""Check the separating projection in a regular specialization and measure discriminants on base lines."""
from pathlib import Path
import sys
from flint import nmod_mpoly, nmod_mpoly_ctx
from qslib import msolve,singular
from inputs import digest
from ebasis import field_rows
fp,gb,src=map(Path,sys.argv[1:4]); p=65521
B=nmod_mpoly_ctx.get(['x','b','y','m','h','g'],p)
F=nmod_mpoly(fp.read_text(),ctx=B)
V=['a2','a3','sig','m'];m=B.gen(3)
def singular_poly(f):
    return str(f).replace(' ','')
A=nmod_mpoly_ctx.get(['h','g'],p)
for power in (0,20):
    coeff=A.from_dict({e[-2:]:c for e,c in F.to_dict().items() if e[3]==power})
    print('COEFF',power,'total degree',coeff.total_degree(),'factors',[(k.total_degree(),e,str(k) if len(k)<16 else str(len(k))+' terms') for k,e in coeff.factor()[1]],flush=True)
# At a point where leading monomials of the generic basis survive: F specializes to a squarefree degree-20
# polynomial with zero reduction. Degree of the minimal polynomial is checked by linear independence of m^0..m^19.
f=F.subs({'h':13,'g':11})
_,rows=field_rows(src,p)
ref=[l[3:] for l in Path(str(gb)+'.log').read_text().splitlines() if l.startswith('LM ')]
code=f'ring init={p},(h0,g0,a2,a3,sig,m),dp; ideal H={gb.read_text().strip()}; ideal J={",".join(rows)}; ring r={p},({",".join(V)}),dp; map ev=init,13,11,a2,a3,sig,m; ideal S=ev(H); ideal G=std(ev(J)); int i; for(i=1;i<=size(S);i++){{print("LM "+string(leadmonom(S[i])));}} print("SAME "+string(size(reduce(S,G))==0 && vdim(G)==20)); attrib(S,"isSB",1);print("EQUAL "+string(size(reduce(G,S))==0)); ideal kb=kbase(G);ideal P; for(i=1;i<=20;i++){{P[i]=reduce(m^(i-1),G);}} matrix mat=coeffs(P,kb,a2*a3*sig*m); print("RANK20 "+string(det(mat)!=0)); print("MEM "+string(reduce({singular_poly(f)},G)==0));'
r=singular.run(code,timeout=120,max_rss_gb=1.5)
lm=ref==[l[3:] for l in r.output.splitlines() if l.startswith('LM ')]
print('SLICE',digest(gb),digest(fp),digest(src),r.ok,r.reason,'generic LM survive',lm, [s for s in r.output.splitlines() if s.startswith(('SAME','EQUAL','RANK20','MEM'))],flush=True)
if not r.ok or not lm or not all(s in r.output.splitlines() for s in ['SAME 1','EQUAL 1','RANK20 1','MEM 1']):
    print(r.output[-600:]);sys.exit(3)
if (fp.parent/'aux.txt').exists():
    af=nmod_mpoly((fp.parent/'aux.txt').read_text(),ctx=B).subs({'h':13,'g':11})
    print('FIBRE', 'squarefree',f.discriminant('m')!=0,'auxiliary degree',af.degrees()[3], 'gcd degree',f.gcd(af).degrees()[3],flush=True)
    assert f.discriminant('m')!=0 and af and f.gcd(af).degrees()[3]<20
# Family/plane curves have to be identified in two variables. Line factors alone do not identify them.
C=nmod_mpoly_ctx.get(['t','m'],p); t,u=C.gens(); z=C.constant(0)
for name,h,g in [('g=6',t,C.constant(6)),('generic',3+5*t,7-2*t)]:
    f=F.compose(z,z,z,u,h,g,ctx=C)
    e=f.discriminant('m')
    print('DISCLINE',name,e.total_degree(),[(w.total_degree(),k) for w,k in e.factor()[1]],flush=True)
