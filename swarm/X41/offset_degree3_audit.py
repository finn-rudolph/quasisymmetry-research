# Last updated 2026-11-22 16:55 by X41 (Codex), structural assistant
"""Replay the exact degree-three trace and extract a dependency-minimal proof."""
import gzip,json,subprocess,time,resource,hashlib
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
d=json.loads(gzip.decompress((H/'runs/offset_degree3.json.gz').read_bytes()))
names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);start=time.time()
old=json.loads(gzip.decompress((H/'runs/offset_linear_certificate.json.gz').read_bytes()))
E=max((parse(s,c,names) for s,e in old['determinant_factors']),key=len)
steps=d.get('steps',[])
for shard in d.get('step_shards',[]):
    raw=(H/'runs'/shard['file']).read_bytes();assert hashlib.sha256(raw).hexdigest()==shard['sha256']
    chunk=json.loads(gzip.decompress(raw));assert chunk['first_step']==len(steps)
    steps.extend(chunk['steps'])
state={r['label']:[parse(s,c,names) for s in r['coefficients']] for r in d['initial']}
node={r['label']:'i:'+r['label'] for r in d['initial']};parents={};history={}
for i,s in enumerate(steps):
    lab=s['row'];pivot=s['pivot'];m,n=[parse(t,c,names) for t in s['multipliers']]
    content=parse(s['removed_content'],c,names)
    assert content.gcd(E).is_constant()
    before=state[lab];P=state[pivot]
    after=[(m*r-n*p)/content for r,p in zip(before,P)]
    assert all(m*r-n*p==content*t for r,p,t in zip(before,P,after))
    new='s:'+str(i);parents[new]=[node[lab],node[pivot]];history[new]=s
    node[lab]=new;state[lab]=after
for p in d['pivots']:
    assert state[p['label']]==[parse(s,c,names) for s in p['coefficients']]
targets=[node['q0'],node['q1']];needed=set()
def visit(n):
    if n in needed:return
    needed.add(n)
    for p in parents.get(n,[]):visit(p)
for n in targets:visit(n)
selected_steps=[(i,s) for i,s in enumerate(steps) if 's:'+str(i) in needed]
selected_initial=[r for r in d['initial'] if 'i:'+r['label'] in needed]
assert all(not r['label'].startswith('c') for r in selected_initial)
assert all(not p for p in state['q0'][:7])
assert all(not p for p in state['q1'][:8]) and state['q1'][8].is_one()
sources=[('C',d['chart_guard']),('linear_u1',str(state['q0'][7]))]
sources += [('step_'+str(i),s['removed_content']) for i,s in selected_steps]
factors={};source_info=[]
for lab,s in sources:
    f=parse(s,c,names)
    assert f.gcd(E).is_constant(),('Unexpected E divisor',lab)
    if f.is_constant():continue
    unit,fac=f.factor();check=c.constant(unit)
    ids=[]
    for q,e in fac:
        check*=q**e;q=q/q.leading_coefficient();key=str(q)
        if key not in factors:factors[key]={'id':len(factors),'polynomial':key,'terms':len(q),'degrees':list(q.degrees())}
        ids.append([factors[key]['id'],int(e)])
    assert check==f
    source_info.append({'source':lab,'factor_ids':ids})
    print('FACTOR',lab,'terms',len(f),'factors',[(len(q),int(e)) for q,e in fac],
          'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise SystemExit('Light RSS bound, no new claim')
record={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),
        'names':names,'monomials':d['monomials'],'base_guards':d['base_guards'],
        'initial':selected_initial,'steps':selected_steps,'targets':targets,
        'final_linear_rows':[[str(a) for a in state['q0']],[str(a) for a in state['q1']]],
        'denominator_factors':list(factors.values()),'sources':source_info,
        'scope':'Exact replayed row identities force u1=u2=0 where all listed factors are nonzero. Every factor is coprime to E, so this chart meets every component of E. C3 reconstructs u3=0. No full-background necessity claimed.'}
payload=gzip.compress((json.dumps(record,separators=(',',':'),default=int)+'\n').encode(),mtime=0)
assert len(payload)<2000000,len(payload)
(H/'runs/offset_degree3_certificate.json.gz').write_bytes(payload)
print('DONE selected initial',len(selected_initial),'steps',len(selected_steps),'factors',len(factors),
      'bytes',len(payload),'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
