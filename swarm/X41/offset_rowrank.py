# Last updated 2026-11-22 17:01 by X41 (Codex), structural assistant
"""Light polynomial Gaussian elimination; background divisions are recorded."""
import argparse,gzip,json,subprocess,time,resource,re
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--input',default='offset_eliminate');ap.add_argument('--tag',default='offset_rowrank')
args=ap.parse_args();assert all(re.fullmatch(r'[A-Za-z0-9_]+',s) for s in [args.input,args.tag])
d=json.loads(gzip.decompress((H/'runs'/(args.input+'.json.gz')).read_bytes()))
names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
rows=[];seen=set();start=time.time();steps=[];pivots=[]
for r in d['rows']:
    if tuple(r['coefficients']) in seen:continue
    seen.add(tuple(r['coefficients']))
    coeff=[parse(s,c,names) for s in r['coefficients']]
    rows.append((r['index'],[coeff[j] for j in [2,3,4,0,1]]))
for col in range(5):
    eligible=[(sum(len(p) for p in R),i) for i,(lab,R) in enumerate(rows) if R[col]]
    if not eligible:continue
    _,i=min(eligible);lab,P=rows.pop(i);pivots.append((lab,col,P))
    print('PIVOT',lab,'column',col,'terms',[len(a) for a in P],
          'degrees',P[col].degrees(),'seconds',round(time.time()-start,3),flush=True)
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
            steps.append({'row':rlab,'pivot':lab,'column':col,
                          'multipliers':[str(m),str(n)],'removed_content':str(common),
                          'row_after':[str(a) for a in T]})
            nextrows.append((rlab,T))
        print('ROW',rlab,'terms',[len(a) for a in T],
              'content terms',len(common) if common else 0,
              'seconds',round(time.time()-start,3),flush=True)
        rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        if rss>200000 or sum(len(a) for a in T)>30000:
            raise SystemExit('Light-work soft bound reached; no exclusion claim.')
    rows=nextrows
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),
     'base_guards':d['base_guards'],'chart_guard':d['chart_guard'],
     'order':['u1^2','u1*u2','u2^2','u1','u2'],
     'pivots':[{'index':lab,'column':col,'coefficients':[str(a) for a in P]} for lab,col,P in pivots],
     'steps':steps,'scope':'Gaussian rank over background fraction field; all divisions recorded, not all backgrounds.'}
payload=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0)
assert len(payload)<2000000
(H/'runs'/(args.tag+'.json.gz')).write_bytes(payload)
print('DONE rank',len(pivots),'seconds',round(time.time()-start,3),
      'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
