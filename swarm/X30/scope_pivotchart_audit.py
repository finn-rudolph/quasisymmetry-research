"""Independent raw-coefficient audit of w=y-1 exported chart.

Evaluates original sparse monomials over FLINT using a single common
denominator for each row. Does not import guarded_algebra or the producer.
"""
import gzip,json,time
from pathlib import Path
from flint import fmpq,fmpq_mpoly_ctx,fmpq_mpoly
start=time.time();prefix='swarm/X30/runs/scope_pivotchart'
state=json.loads(gzip.decompress(Path(prefix+'_stage4.json.gz').read_bytes()))
out=json.loads(gzip.decompress(Path(prefix+'_system.json.gz').read_bytes()))
ctx=fmpq_mpoly_ctx.get(state['variables'],ordering='lex')
guards=[fmpq_mpoly(g,ctx) for g in ['x','y','y-1','y-3']]
sub={name:(fmpq_mpoly(v['numerator'],ctx),tuple(v['denominator_powers'])) for name,v in state['substitutions'].items()}
cache={};gc={}
def guard_power(i,k):
    key=(i,k)
    if key not in gc:gc[key]=guards[i]**k
    return gc[key]
def evaluate(rec,old):
    termdata=[];den=[0]*4
    for coefficient,mon in rec['terms']:
        num=ctx.constant(coefficient);dd=[0]*4
        for name,k in zip(old,mon):
            if not k:continue
            key=(name,k)
            if key not in cache:
                sn,sd=sub[name];cache[key]=(sn**k,tuple(v*k for v in sd))
            sn,sd=cache[key];num*=sn;dd=[a+b for a,b in zip(dd,sd)]
        termdata.append((num,dd));den=[max(a,b) for a,b in zip(den,dd)]
    total=ctx.constant(0)
    for num,dd in termdata:
        for i,(a,b) in enumerate(zip(den,dd)):
            if a>b:num*=guard_power(i,a-b)
        total+=num
    return total,den

d1=json.loads(Path('swarm/X30/runs/scope_eta_mode2_e1.json').read_text())
d2=json.loads(Path('swarm/X30/runs/scope_eta_mode2_e2.json').read_text())
old=d1['variables'];assert old==d2['variables']
residuals=[]
for n in [2,3,4]:
    records=[r for r in d1['equations'] if r['order']==n]
    for i,rec in enumerate(records):
        v=evaluate(rec,old)
        if n==4 and i==0:residuals.append(v)
        else:assert not v[0],('selected first-order row',n,i)
print('all selected original first-order equations PASS',flush=True)
for rec in d2['equations']:
    if (rec['key'][3],rec['key'][2])==(2,2):residuals.append(evaluate(rec,old))
assert len(residuals)==len(out['equations'])==7
for i,((num,den),rec) in enumerate(zip(residuals,out['equations'])):
    expected=fmpq_mpoly(rec['equation'],ctx)*fmpq(rec['rational_scale'])
    ed=rec['denominator_powers']
    for j,(a,b) in enumerate(zip(den,ed)):
        if a>b:expected*=guard_power(j,a-b)
        elif b>a:num*=guard_power(j,b-a)
    assert num==expected,('retained equation mismatch',i)
print('all seven exported equations independently reconstructed PASS',flush=True)
ms=Path(prefix+'_system.ms').read_text().splitlines()
assert ms[0]==','.join(out['variables']) and ms[1]=='0'
expected=',\n'.join([r['equation'] for r in out['equations']]+[out['guard']])+'\n'
assert '\n'.join(ms[2:])+'\n'==expected
assert '(' not in expected and ')' not in expected
print('guard x*y*(y-1)*(y-3), fully expanded solver text PASS',flush=True)
Path(prefix+'_audit.json').write_text(json.dumps({'passed':True,'seconds':time.time()-start,
    'method':'direct original sparse coefficient evaluation, independent FLINT common denominator'},indent=2))
print('elapsed',time.time()-start,flush=True)
