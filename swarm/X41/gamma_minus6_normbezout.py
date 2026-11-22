# Last updated 2026-11-22 17:29 by X41 (Codex), structural assistant
"""Exact univariate Bezout witness for the two degree104 line norms."""
import gzip,json,subprocess,time,resource
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_poly,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
d=json.loads(gzip.decompress((H/'runs/gamma_minus6.json.gz').read_bytes()))
c=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex);start=time.time()
def univ(s):
    p=parse(s,c,d['names']);assert not any(p.degrees()[:2])
    values=[0]*(p.degrees()[2]+1)
    for mon,co in p.to_dict().items():values[mon[2]]=co
    return fmpq_poly(values)
N=[univ(r['norm']) for r in d['rows']];Q=univ(d['graph_Q8']);C=Q**6
q0,r0=divmod(N[0],C);q1,r1=divmod(N[1],C);assert not r0 and not r1
g,s,t=q0.xgcd(q1);assert g==1 and s*q0+t*q1==1
assert s*N[0]+t*N[1]==C
record={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),
        'variable':'x in the stored polynomial strings denotes z',
        'norm_quotients':[str(q0),str(q1)],'bezout':[str(s),str(t)],
        'identity':'bezout[0]*norm0 + bezout[1]*norm1 = graph_Q8^6',
        'scope':'Exact polynomial identity over Q[z], no parameter localization.'}
payload=gzip.compress((json.dumps(record,separators=(',',':'))+'\n').encode(),mtime=0)
assert len(payload)<2000000,len(payload)
(H/'runs/gamma_minus6_normbezout.json.gz').write_bytes(payload)
print('VERIFIED exact Bezout identity; quotient degrees',q0.degree(),q1.degree(),
      'multiplier degrees',s.degree(),t.degree(),'bytes',len(payload),
      'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
