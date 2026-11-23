# Last updated 2026-11-22 20:04 by X41 (Codex), structural assistant
"""Exact finite z container for the h=0 offset rank-drop locus; no GB."""
import gzip,json,time,subprocess,resource
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent;d=json.loads(gzip.decompress((H/'runs/hzero_rank_elim.json.gz').read_bytes()))
names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);z,A,B=c.gens();start=time.time()
res=d['resultants'];f0=[parse(p,c,names) for p,e in res[0]['factors']]
q=next(p for p in f0 if len(p)==8);p=next(p for p in f0 if len(p)==173)
f1=[parse(p,c,names) for p,e in res[1]['factors']];r=next(p for p in f1 if len(p)==85)
f3=[parse(p,c,names) for p,e in res[3]['factors']];s=next(p for p in f3 if len(p)==35)
assert q.gcd(p)==1 and q.gcd(s)==1 and p.gcd(r)==1
def associate(a,b):
    ratio=a/b;assert len(ratio)==1 and ratio.degrees()==(0,0,0);return str(ratio)
factors={'Q':q,'P':p,'R':r,'S':s}
units=[associate(parse(res[0]['resultant_primitive'],c,names),q*p),
       associate(parse(res[1]['resultant_primitive'],c,names),q*q*r),
       associate(parse(res[3]['resultant_primitive'],c,names),s*p)]
records=[];container=c.constant(1)
for a,b in [('Q','P'),('Q','S'),('P','R')]:
    R=factors[a].resultant(factors[b],'A');assert R and R.degrees()[1:]==(0,0)
    k=min(m[0] for m in R.to_dict());R=R/z**k;R=R/R.leading_coefficient()
    records.append({'pair':[a,b],'nonzero_resultant_z_power_removed':k,'polynomial':str(R)})
    container*=R
    print('RESULTANT',a,b,'degree',R.degrees()[0],'terms',len(R),'seconds',round(time.time()-start,3),
          'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise SystemExit('Light RSS bound; no conclusion from stop')
derivative=container.derivative('z');common=container.gcd(derivative);squarefree=container/common
unit,ff=squarefree.factor()
print('SQUAREFREE CONTAINER degree',squarefree.degrees()[0],'factors',[(len(p),e,p.degrees()) for p,e in ff],flush=True)
output={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),
        'names':names,'guard':'z!=0','factors':{key:str(value) for key,value in factors.items()},
        'resultant_factor_units':units,'pair_resultants':records,'container':str(squarefree),
        'container_factors':[[str(p),int(e)] for p,e in ff],
        'implication':'Every rank-drop point satisfies Q*P=Q^2*R=S*P=0, hence either Q=P=0, Q=S=0, or P=R=0. Therefore the displayed nonzero univariate container vanishes.'}
payload=gzip.compress((json.dumps(output,default=int)+'\n').encode(),mtime=0);assert len(payload)<2000000
(H/'runs/hzero_rank_container.json.gz').write_bytes(payload)
print('DONE bytes',len(payload),'seconds',round(time.time()-start,3),flush=True)
