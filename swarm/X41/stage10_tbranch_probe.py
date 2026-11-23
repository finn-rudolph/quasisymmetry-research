# Last updated 2026-11-22 22:22 by X41 (Codex), structural assistant
"""Exact finite T-branch fibre and leading coefficients for generic stage10 completeness."""
import gzip,json,time,subprocess
from pathlib import Path
from flint import fmpq_poly,fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent;start=time.time();d=json.loads(gzip.decompress((H/'runs/stage10_background_probe.json.gz').read_bytes()))
c=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex);polys={k:parse(s,c,d['names']) for k,s in d['polynomials'].items()}
T=polys['T'];ta=sum(co*6**m[2] for m,co in T.to_dict().items() if m[0]==1);tc=sum(co*6**m[2] for m,co in T.to_dict().items() if m[0]==0);a0=-tc/ta
def at(f):
    vv=[0]*(f.degrees()[1]+1)
    for m,co in f.to_dict().items():vv[m[1]]+=co*a0**m[0]*6**m[2]
    return fmpq_poly(vv)
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'names':d['names'],'A0':str(a0),'polynomials':{},'leading':{},'gcds':{}}
for k in ['J','R','S','L']:
    f=polys[k];lc=c.from_dict({(m[0],0,m[2],m[3]):co for m,co in f.to_dict().items() if m[1]==f.degrees()[1]});q=at(f)
    out['polynomials'][k]=[str(a) for a in q.coeffs()];out['leading'][k]={'generic_B_degree':int(f.degrees()[1]),'coefficient':str(lc),'fibre_B_degree':q.degree(),'value':str(q[q.degree()])}
for pair in [('J','L'),('R','S')]:
    f,g=[at(polys[k]) for k in pair];gg,s,t=f.xgcd(g);assert gg==s*f+t*g
    out['gcds']['_'.join(pair)]={'gcd':[str(a) for a in gg.coeffs()],'s':[str(a) for a in s.coeffs()],'t':[str(a) for a in t.coeffs()]}
    print('PAIR',pair,'degrees',f.degree(),g.degree(),'gcd degree',gg.degree(),flush=True)
packed=gzip.compress(json.dumps(out,separators=(',',':'),default=int).encode(),mtime=0);assert len(packed)<1900000
(H/'runs/stage10_tbranch_probe.json.gz').write_bytes(packed)
print('DONE',round(time.time()-start,3),flush=True)
