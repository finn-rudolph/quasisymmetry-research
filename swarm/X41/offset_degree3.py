# Last updated 2026-11-22 16:52 by X41 (Codex), structural assistant
"""Authorized light degree-three offset linear algebra, without a GB solver.

Polynomial contents are recorded. In particular the known exceptional factor
E is NEVER divided away. A light-work size/RSS stop is not a mathematical result.
"""
import gzip,json,subprocess,time,resource,hashlib
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse,clean,clear_substitution
H=Path(__file__).resolve().parent
offset=json.loads(gzip.decompress((H/'runs/affine_offsets.json.gz').read_bytes()))
old=json.loads(gzip.decompress((H/'runs/offset_eliminate.json.gz').read_bytes()))
cert=json.loads(gzip.decompress((H/'runs/offset_linear_certificate.json.gz').read_bytes()))
names=old['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);gen=c.gens();zero=c.constant(0)
E=max((parse(s,c,names) for s,e in cert['determinant_factors']),key=len)
assert len(E)==1553
C=parse(old['chart_guard'],c,names);B=-parse(old['u3_numerator'],c,names)
guards=set(old['base_guards']);start=time.time();records=[];steps=[];pivots=[];seen=set()
monomials=[(3,0),(2,1),(1,2),(0,3),(2,0),(1,1),(0,2),(1,0),(0,1)]
def columns(f):
    grouped=[{} for _ in monomials]
    for mon,co in f.to_dict().items():
        assert mon[4]==0 and mon[2:4] in monomials
        mm=mon[:2]+(0,0,0)+mon[5:]
        grouped[monomials.index(mon[2:4])][mm]=co
    return [c.from_dict(a) for a in grouped]
base=[]
for r in old['rows']:
    if r['index'] not in [0,1,3,11]:continue
    base.append(('q'+str(r['index']),parse(r['polynomial'],c,names)))
for r in offset['rows']:
    if r['constant_terms'] or r['normal_degree']!=3 or r['polynomial'] in seen:continue
    seen.add(r['polynomial']);f=parse(r['polynomial'],c,names)
    f=clear_substitution(f,4,C,B,c)
    while True:
        divisor=f.gcd(C)
        if divisor.is_constant():break
        f=f/divisor
    f=clean(f,c,guards)
    print('CUBIC',r['index'],'terms',len(f),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    base.append(('c'+str(r['index']),f))
rows=[]
for label,f in base:
    rows.append((label,columns(f)))
    if label.startswith('q'):
        rows.append((label+'*u1',columns(f*gen[2])))
        rows.append((label+'*u2',columns(f*gen[3])))
initial=[{'label':label,'coefficients':[str(a) for a in R]} for label,R in rows]
status='completed';error=None
try:
    for col in range(9):
        eligible=[]
        for i,(lab,R) in enumerate(rows):
            if not R[col]:continue
            # Prefer pivots nonzero at the generic point of E=0.
            on_E=not R[col].gcd(E).is_constant()
            eligible.append((on_E,sum(len(p) for p in R),i))
        if not eligible:continue
        on_E,_,i=min(eligible);lab,P=rows.pop(i);pivots.append((lab,col,P))
        print('PIVOT',lab,'column',col,'contains_E',on_E,'terms',[len(a) for a in P],
              'seconds',round(time.time()-start,3),flush=True)
        nextrows=[]
        for rlab,R in rows:
            if not R[col]:nextrows.append((rlab,R));continue
            div=P[col].gcd(R[col]);m=P[col]/div;n=R[col]/div
            T=[m*r-n*p for r,p in zip(R,P)]
            common=None
            for a in T:
                if a:common=a if common is None else common.gcd(a)
            if common:
                kept_E=0
                while not common.gcd(E).is_constant():
                    common=common/E;kept_E+=1
                T=[a/common for a in T]
                steps.append({'row':rlab,'pivot':lab,'column':col,
                              'multipliers':[str(m),str(n)],'removed_content':str(common),
                              'retained_E_power':kept_E})
                nextrows.append((rlab,T))
            print('ROW',rlab,'terms',[len(a) for a in T],
                  'content terms',len(common) if common else 0,
                  'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
            if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000 or sum(len(a) for a in T)>30000:
                raise RuntimeError('Authorized light-work soft bound; no conclusion from this stop.')
        rows=nextrows
except RuntimeError as exc:
    status='light_bound';error=str(exc);print(error,flush=True)
stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
out={'updated':stamp,'status':status,'error':error,'names':names,'monomials':monomials,
     'chart_guard':str(C),'base_guards':sorted(guards),'initial':initial,
     'pivots':[{'label':lab,'column':col,'coefficients':[str(a) for a in P]} for lab,col,P in pivots],
     'steps':steps,'scope':'Recorded polynomial matrix arithmetic; all contents require audit; E was not inverted.'}
payload=gzip.compress((json.dumps(out,separators=(',',':'),default=int)+'\n').encode(),mtime=0)
if len(payload)<2000000:
    (H/'runs/offset_degree3.json.gz').write_bytes(payload)
else:
    print('Trace exceeds 2 MB: save exact dependency graph in bounded gzip shards.',flush=True)
    chunks=[]
    for number,begin in enumerate(range(0,len(steps),8)):
        chunk={'updated':stamp,'first_step':begin,'steps':steps[begin:begin+8]}
        raw=gzip.compress((json.dumps(chunk,separators=(',',':'),default=int)+'\n').encode(),mtime=0)
        assert len(raw)<2000000
        name='offset_degree3_steps_'+str(number).zfill(2)+'.json.gz'
        (H/'runs'/name).write_bytes(raw)
        chunks.append({'file':name,'sha256':hashlib.sha256(raw).hexdigest(),'first_step':begin,'count':len(chunk['steps'])})
    out['step_shards']=chunks
    out.pop('steps')
    payload=gzip.compress((json.dumps(out,separators=(',',':'),default=int)+'\n').encode(),mtime=0)
    assert len(payload)<2000000
    (H/'runs/offset_degree3.json.gz').write_bytes(payload)
print('DONE',status,'pivots',len(pivots),'bytes',len(payload),'seconds',round(time.time()-start,3),
      'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
