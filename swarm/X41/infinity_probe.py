# Last updated 2026-11-22 17:20 by X41 (Codex)
"""Light support-only test for weighted properness at (h,g)=(1,6).
No Groebner solver. Pure-coordinate axes obstruct a leading-form certificate.
"""
import gzip,hashlib,itertools,json,resource,subprocess,time
from pathlib import Path
import numpy as np
from flint import fmpq_mpoly_ctx,Ordering
from bounded_inverse import parse_specialized
H=Path(__file__).resolve().parent
start=time.time();src=H/'runs'/'affine10.json.gz';d=json.loads(gzip.decompress(src.read_bytes()))
names=['vs1','vr2','vr3','a2v','a3v'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
rows=[];seen=set()
for row in d['rows']:
    text=row['polynomial']
    if text in seen:continue
    seen.add(text);f=parse_specialized(text,c,names,1,6)
    if f:rows.append((row,f))
supports=[np.array(list(f.to_dict()),dtype=np.int16) for _,f in rows]
pure=[]
for j,n in enumerate(names):
    options=[]
    for i,(_,f) in enumerate(rows):
        for m,co in f.to_dict().items():
            if m[j] and sum(m)==m[j]:options.append([i,int(m[j]),str(co)])
    pure.append(options);print('PURE',n,options,flush=True)
candidates=[];total=0
weight_list=itertools.product(range(1,9),repeat=5)
while True:
    group=list(itertools.islice(weight_list,512))
    if not group:break
    weights=np.array(group,dtype=np.int16);covered=np.zeros((len(group),5),dtype=bool)
    for i,support in enumerate(supports):
        maxima=(weights@support.T).max(axis=1)
        for j in range(5):
            for ii,power,_ in pure[j]:
                if ii==i:covered[:,j]|=(weights[:,j]*power==maxima)
    good=np.nonzero(covered.all(axis=1))[0];total+=len(group)
    for k in good:candidates.append(group[int(k)])
print('AXIS-FREE CANDIDATES',len(candidates),'tested',total,'first',candidates[:20],flush=True)
for weights in [(1,1,1,1,1),(2,1,3,3,5)]+candidates[:1]:
    uncovered=[];tops=[]
    for support,(_,f) in zip(supports,rows):
        W=max(sum(int(a)*b for a,b in zip(m,weights)) for m in f.to_dict())
        tops.append(c.from_dict({m:co for m,co in f.to_dict().items() if sum(int(a)*b for a,b in zip(m,weights))==W}))
    for j,n in enumerate(names):
        if not any(any(m[j] and sum(m)==m[j] for m in f.to_dict()) for f in tops):uncovered.append(n)
    print('WEIGHT',weights,'unexcluded coordinate axes',uncovered,'top terms',[len(f) for f in tops],flush=True)
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
     'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'names':names,
     'pure_monomials':dict(zip(names,pure)),'tested_weight_box':'[1,8]^5',
     'axis_free_weights':candidates,'scope':'Necessary coordinate-axis coverage only; no properness or GB conclusion.'}
(H/'runs'/'infinity_probe.json').write_text(json.dumps(out,indent=2)+'\n')
print('DONE seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
