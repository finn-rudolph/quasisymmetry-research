# Last updated 2026-11-22 23:14 by X41 (Codex), structural assistant
"""Exact specialization of necessary T backgrounds to H=7r+z−24=0."""
import gzip,json,time,subprocess
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent;start=time.time();d=json.loads(gzip.decompress((H/'runs/stage10_T_parameter.json.gz').read_bytes()));names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,r,z=c.gens()
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'names':names,'parameter_map':'z=24-7*r','restrictions':{}}
for k in ['J','L','R','S']:
    f=parse(d['substitutions'][k]['primitive'],c,names);q=c.constant(0)
    for m,co in f.to_dict().items():assert not m[0];q+=co*B**m[1]*r**m[2]*(24-7*r)**m[3]
    unit,factors=q.factor() if q else (0,[])
    out['restrictions'][k]={'polynomial':str(q),'B_degree':int(q.degrees()[1]) if q else -1,'unit':str(unit),'factors':[[str(f),int(e)] for f,e in factors]}
    print(k,'B degree',out['restrictions'][k]['B_degree'],'terms',len(q),'factors',[(len(f),int(e),list(f.degrees())) for f,e in factors],flush=True)
R,S=[parse(out['restrictions'][k]['polynomial'],c,names) for k in ['R','S']]
res=R.resultant(S,'B');assert res and res.degrees()[:2]==(0,0)
out['true_affine_resultant']={'polynomial':str(res),'r_degree':int(res.degrees()[2]),'value_at_r6':str(sum(co*6**int(m[2]) for m,co in res.to_dict().items()))}
assert out['true_affine_resultant']['value_at_r6']!='0'
print('TRUE_AFFINE_RESULTANT r-degree',res.degrees()[2],flush=True)
payload=gzip.compress(json.dumps(out,separators=(',',':'),default=int).encode(),mtime=0);assert len(payload)<1900000
(H/'runs/stage10_T_Hline.json.gz').write_bytes(payload);print('DONE',round(time.time()-start,3),flush=True)
