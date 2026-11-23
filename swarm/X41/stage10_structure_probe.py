# Last updated 2026-11-22 22:10 by X41 (Codex), structural assistant
"""Exact low-dimensional structure of stage10 offset rank minors; no GB."""
import gzip,json,time,subprocess,resource
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent;start=time.time()
d=json.loads(gzip.decompress((H/'runs/stage10_linear_minors.json.gz').read_bytes()))
c=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex);common=parse(d['common_after_parameter_units'],c,d['names'])
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'names':d['names'],'quotients':[]}
for row in d['nonzero_minors']:
    f=parse(row['polynomial'],c,d['names']);q,rem=divmod(f,common);assert not rem
    a,ff=q.factor();prod=c.constant(a)
    for t,e in ff:prod*=t**e
    assert prod==q
    out['quotients'].append({'indices':row['indices'],'polynomial':str(q),'scalar':str(a),'factors':[[str(t),int(e)] for t,e in ff]})
    print('MINOR',row['indices'],'quotient degree',q.degrees(),'terms',len(q),'factors',[(len(t),t.degrees(),int(e)) for t,e in ff],flush=True)
data=gzip.compress(json.dumps(out,separators=(',',':')).encode(),mtime=0);assert len(data)<1900000
(H/'runs/stage10_structure_probe.json.gz').write_bytes(data)
E=parse(d['common_divided_by_T'],c,d['names']);T=parse(d['T_scaled'],c,d['names'])
extra={}
for name in ['scaled_offset_scalar','scaled_offset_scalar09']:
    dd=json.loads(gzip.decompress((H/'runs'/(name+'.json.gz')).read_bytes()))
    F=parse(dd['primitive_consistency'],c,d['names'])
    for label,g in [('T',T),('E',E)]:
        q,rem=divmod(F,g);gg=F.gcd(g)
        extra[name+'_'+label]={'divisible':not rem,'remainder_terms':len(rem),'remainder_degrees':list(map(int,rem.degrees())),
                             'gcd':str(gg)}
        print('COMPAT',name,label,'divides',not rem,'gcd degrees',gg.degrees(),'remainder terms',len(rem),flush=True)
out['compatibility_checks']=extra
data=gzip.compress(json.dumps(out,separators=(',',':')).encode(),mtime=0);assert len(data)<1900000
(H/'runs/stage10_structure_probe.json.gz').write_bytes(data)
print('DONE seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
