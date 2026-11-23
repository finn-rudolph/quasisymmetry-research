# Last updated 2026-11-22 20:02 by X41 (Codex), structural assistant
"""Normalize the h=0 exact offset linear rows; inspect their rank-drop ideal."""
import gzip,json,time,subprocess,resource,itertools
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
d=json.loads(gzip.decompress((H/'runs/hzero_offset_factors.json.gz').read_bytes()))
oldnames=d['names'];old=fmpq_mpoly_ctx.get(oldnames,ordering=Ordering.lex)
names=['z','A','B'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);z,A,B=c.gens()
start=time.time();rows=[];records=[]
for i,r in enumerate(d['linear_rows']):
    pp=[parse(s,old,oldnames) for s in r['coefficients']]
    weight=max(m[0]+3*m[3]+5*m[4] for p in pp for m in p.to_dict())
    rr=[]
    for p in pp:
        terms={}
        for m,co in p.to_dict().items():
            assert m[1]==m[2]==0
            diff=weight-m[0]-3*m[3]-5*m[4]
            assert diff>=0 and diff%2==0
            terms[(diff//2,m[3],m[4])]=co
        rr.append(c.from_dict(terms))
    rows.append(rr);records.append({'source':r['source'],'weight':weight,'coefficients':list(map(str,rr))})
    print('ROW',i,'weight',weight,'terms',[len(p) for p in rr],'degrees',[p.degrees() for p in rr],flush=True)
minors=[]
for i,j in itertools.combinations(range(len(rows)),2):
    det=rows[i][0]*rows[j][1]-rows[i][1]*rows[j][0]
    const,factors=det.factor();nonunits=[]
    for p,e in factors:
        if p==z:continue
        nonunits.append((p,e))
    print('MINOR',i,j,'factors',[(len(p),e,p.degrees()) for p,e in factors],flush=True)
    minors.append({'pair':[i,j],'polynomial':str(det),'factors':[[str(p),int(e)] for p,e in factors]})
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),
     'guard':'z!=0; pullback tau!=0 via z=tau^-2, X=tau^3*A,Y=tau^5*B',
     'names':names,'rows':records,'minors':minors}
(H/'runs/hzero_rank_locus.json.gz').write_bytes(gzip.compress((json.dumps(out,default=int)+'\n').encode(),mtime=0))
print('DONE seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
