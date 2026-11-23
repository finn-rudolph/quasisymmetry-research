# Last updated 2026-11-22 20:06 by X41 (Codex), structural assistant
"""Refine the finite h=0 rank-drop container by extra exact resultants."""
import gzip,json,time,subprocess,resource
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
d=json.loads(gzip.decompress((H/'runs/hzero_rank_container.json.gz').read_bytes()))
e=json.loads(gzip.decompress((H/'runs/hzero_rank_elim.json.gz').read_bytes()))
names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);z,A,B=c.gens();start=time.time()
factors={k:parse(v,c,names) for k,v in d['factors'].items()}
extra=parse(e['resultants'][5]['resultant_primitive'],c,names)
assert e['resultants'][5]['pair']==[0,5]
records=[];extras={}
for lab in ['Q','R']:
    raw=factors[lab].resultant(extra,'A');assert raw and raw.degrees()[1:]==(0,0)
    power=min(m[0] for m in raw.to_dict());res=raw/z**power;res=res/res.leading_coefficient();extras[lab]=res
    print('EXTRA RESULTANT',lab,'degree',res.degrees()[0],'terms',len(res),'seconds',round(time.time()-start,3),
          'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    records.append({'factor':lab,'z_power_removed':power,'polynomial':str(res)})
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise SystemExit('Light RSS bound; no conclusion from stop')
product=c.constant(1);branches=[]
for i,lab in enumerate(['Q','Q','R']):
    w=parse(d['pair_resultants'][i]['polynomial'],c,names);common=w.gcd(extras[lab]);product*=common
    unit,fac=common.factor()
    print('BRANCH',d['pair_resultants'][i]['pair'],'gcd degree',common.degrees()[0],
          'factors',[(len(p),ee,p.degrees()) for p,ee in fac],flush=True)
    branches.append({'branch':d['pair_resultants'][i]['pair'],'extra':lab,'gcd':str(common),
                     'factors':[[str(p),int(ee)] for p,ee in fac]})
refined=product/product.gcd(product.derivative('z'));refined=refined/refined.leading_coefficient()
print('REFINED DEGREE',refined.degrees()[0],flush=True)
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'names':names,
     'guard':'z!=0','extra_plane_polynomial':str(extra),'resultants':records,
     'branches':branches,'refined_container':str(refined)}
payload=gzip.compress((json.dumps(out,default=int)+'\n').encode(),mtime=0);assert len(payload)<2000000
(H/'runs/hzero_rank_refine.json.gz').write_bytes(payload)
print('DONE bytes',len(payload),'seconds',round(time.time()-start,3),flush=True)
