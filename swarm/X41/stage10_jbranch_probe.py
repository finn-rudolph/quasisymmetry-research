# Last updated 2026-11-22 22:12 by X41 (Codex), structural assistant
"""Exact fibre resultants for the J=0 stage10 exceptional-offset branch."""
import json,gzip,time,subprocess,resource
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent;start=time.time()
d=json.loads(gzip.decompress((H/'runs/stage10_background_probe.json.gz').read_bytes()))
c=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex);two=fmpq_mpoly_ctx.get(['A','B'],ordering=Ordering.lex)
def at(f):
    dd={}
    for m,co in f.to_dict().items():dd[m[:2]]=dd.get(m[:2],0)+co*6**m[2]
    return two.from_dict(dd)
J=at(parse(d['polynomials']['J'],c,d['names']));E=at(parse(d['polynomials']['E'],c,d['names']))
R=E.resultant(J,'B');g=R;records=[]
for name in ['scaled_offset_scalar','scaled_offset_scalar09']:
    dd=json.loads(gzip.decompress((H/'runs'/(name+'.json.gz')).read_bytes()))
    for rr in dd['equations']:
        L=at(parse(rr['primitive_linear'],c,d['names']));result=J.resultant(L,'B');assert result
        g=g.gcd(result);records.append({'source_file':name,'source_index':rr['source_index'],'resultant':str(result),'gcd':str(g)})
        print('ROW',rr['source_index'],'resultant degree',result.degrees()[0],'common',g.degrees()[0],flush=True)
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'fibre':{'r':6,'z':1},
     'EJ_resultant':str(R),'necessary_resultants':records,'common':str(g),'scope':'Exact fibre diagnostic. Generic inference additionally requires the proved finite-cover leading coefficients.'}
packed=gzip.compress(json.dumps(out,separators=(',',':')).encode(),mtime=0);assert len(packed)<1900000
(H/'runs/stage10_jbranch_probe.json.gz').write_bytes(packed)
print('DONE',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
