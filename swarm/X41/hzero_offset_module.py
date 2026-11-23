# Last updated 2026-11-22 18:23 by X41 (Codex), structural assistant
"""Light polynomial row module inspection; every removed divisor is recorded."""
import gzip,json,subprocess,time,resource
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
d=json.loads(gzip.decompress((H/'runs/hzero_offsets.json.gz').read_bytes()))
names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
monomials=[(2,0),(1,1),(0,2),(1,0),(0,1)];rows=[];start=time.time();steps=[];pivots=[];seen=set()
for row in d['rows']:
    if row['constant_terms'] or row['offset_degree']>2 or row['polynomial'] in seen:continue
    seen.add(row['polynomial']);f=parse(row['polynomial'],c,names);groups=[{} for _ in monomials]
    for mon,co in f.to_dict().items():
        ex=mon[1:3];assert ex in monomials
        mm=(mon[0],0,0,mon[3],mon[4]);groups[monomials.index(ex)][mm]=co
    rows.append((row['index'],[c.from_dict(x) for x in groups]))
initial=[{'index':lab,'coefficients':[str(a) for a in R]} for lab,R in rows]
for col in range(5):
    eligible=[(sum(len(a) for a in R),i) for i,(lab,R) in enumerate(rows) if R[col]]
    if not eligible:continue
    _,i=min(eligible);lab,P=rows.pop(i);pivots.append((lab,col,P))
    print('PIVOT',lab,'column',col,'terms',[len(a) for a in P],flush=True)
    nextrows=[]
    for rlab,R in rows:
        if not R[col]:nextrows.append((rlab,R));continue
        div=P[col].gcd(R[col]);m=P[col]/div;n=R[col]/div
        T=[m*r-n*p for r,p in zip(R,P)]
        common=None
        for a in T:
            if a:common=a if common is None else common.gcd(a)
        if common:
            T=[a/common for a in T]
            assert all(m*r-n*p==common*t for r,p,t in zip(R,P,T))
            steps.append({'row':rlab,'pivot':lab,'column':col,
                          'multipliers':[str(m),str(n)],'removed_content':str(common),
                          'row_after':[str(a) for a in T]})
            nextrows.append((rlab,T))
        print('ROW',rlab,'terms',[len(a) for a in T],'content terms',len(common) if common else 0,
              'seconds',round(time.time()-start,3),flush=True)
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000 or sum(len(a) for a in T)>30000:
            raise SystemExit('Light-work bound; no conclusion from stop')
    rows=nextrows
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),
     'names':names,'original_guard':'tau!=0','monomials':monomials,'initial':initial,'steps':steps,
     'pivots':[{'index':lab,'column':col,'coefficients':[str(a) for a in P]} for lab,col,P in pivots],
     'scope':'Exact row-operation trace; contents other than rational*tau^k are NEW guards and require separate treatment.'}
payload=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0)
assert len(payload)<2000000,len(payload)
(H/'runs/hzero_offset_module.json.gz').write_bytes(payload)
print('DONE rank',len(pivots),'bytes',len(payload),'seconds',round(time.time()-start,3),
      'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
