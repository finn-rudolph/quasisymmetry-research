# Last updated 2026-11-22 20:08 by X41 (Codex), structural assistant
"""Use the remaining opposite minor pairs to refine the h=0 finite container."""
import gzip,json,time,subprocess,resource
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
d=json.loads(gzip.decompress((H/'runs/hzero_rank_container.json.gz').read_bytes()))
e=json.loads(gzip.decompress((H/'runs/hzero_rank_elim.json.gz').read_bytes()))
r=json.loads(gzip.decompress((H/'runs/hzero_rank_refine.json.gz').read_bytes()))
names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);z,A,B=c.gens();start=time.time()
factors={k:parse(v,c,names) for k,v in d['factors'].items()}
minors=[parse(s,c,names) for s in e['minors_primitive']]
remaining={'Q':parse(r['branches'][0]['gcd'],c,names),'R':parse(r['branches'][2]['gcd'],c,names)}
records=[]
def normalize(f):
    assert f
    power=min(m[0] for m in f.to_dict());q=f/z**power;unit=q.leading_coefficient();q=q/unit
    assert f==unit*z**power*q
    return q,power,str(unit)
for i,j in [(1,4),(2,3)]:
    extra,powz,unit=normalize(minors[i].resultant(minors[j],'B'))
    rec={'pair':[i,j],'plane_polynomial':str(extra),'z_power_removed':powz,'unit':unit,'resultants':[]}
    print('PLANE',i,j,'terms',len(extra),'degrees',extra.degrees(),flush=True)
    for lab in ['Q','R']:
        raw=factors[lab].resultant(extra,'A')
        if not raw:
            rec['resultants'].append({'factor':lab,'polynomial':'0','remaining_gcd':str(remaining[lab])})
            print('ZERO EXTRA RESULTANT',i,j,lab,'remaining',remaining[lab].degrees()[0],flush=True)
            continue
        res,power,unit=normalize(raw);assert res.degrees()[1:]==(0,0)
        remaining[lab]=remaining[lab].gcd(res)
        rec['resultants'].append({'factor':lab,'polynomial':str(res),'z_power_removed':power,'unit':unit,
                                  'remaining_gcd':str(remaining[lab])})
        print('EXTRA',i,j,lab,'degree',res.degrees()[0],'remaining',remaining[lab].degrees()[0],
              'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise SystemExit('Light RSS bound; no conclusion from stop')
    records.append(rec)
product=remaining['Q']*remaining['R'];squarefree=product/product.gcd(product.derivative('z'))
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'names':names,
     'guard':'z!=0','records':records,'remaining':{k:str(v) for k,v in remaining.items()},'container':str(squarefree)}
payload=gzip.compress((json.dumps(out,default=int)+'\n').encode(),mtime=0);assert len(payload)<2000000
(H/'runs/hzero_rank_extra.json.gz').write_bytes(payload)
print('DONE degree',squarefree.degrees()[0],'bytes',len(payload),'seconds',round(time.time()-start,3),flush=True)
