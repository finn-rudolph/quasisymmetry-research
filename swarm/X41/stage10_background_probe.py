# Last updated 2026-11-22 22:10 by X41 (Codex), structural assistant
"""Exact source alignment and generic degree bounds for stage10 background resultants."""
import gzip,json,time,subprocess,resource,itertools,hashlib
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent;start=time.time()
def load(s):return json.loads(gzip.decompress((H/'runs'/s).read_bytes()))
filtered=load('scaled_offsets_stage10_filtered.json.gz');direct=load('scaled_offsets_full10.json.gz')
assert filtered['names']==direct['names'];assert len(filtered['rows'])==len(direct['rows'])==17
old=fmpq_mpoly_ctx.get(direct['names'],ordering=Ordering.lex)
alignment=[]
for i,(f,g) in enumerate(zip(filtered['rows'],direct['rows'])):
    a=parse(f['polynomial'],old,direct['names']);b=parse(g['polynomial'],old,direct['names'])
    assert a==b,('stage10 source mismatch',i);alignment.append(i)
d=load('stage10_linear_minors.json.gz');names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
E=parse(d['common_divided_by_T'],c,names);T=parse(d['T_scaled'],c,names)
s0=load('scaled_offset_scalar.json.gz');s9=load('scaled_offset_scalar09.json.gz')
module10=load('scaled_offset_module_stage10_cubic.json.gz');module11=load('scaled_offset_module_noprod.json.gz')
for lab in ['row_2','row_3']:
    r0=next(q['coefficients'] for q in module10['linear_consequences'] if q['id']==lab)
    r1=next(q['coefficients'] for q in module11['linear_consequences'] if q['id']==lab)
    assert all(parse(a,c,names)==parse(b,c,names) for a,b in zip(r0,r1)),lab
facts0=[parse(q,c,names) for q,e in s0['consistency_factorization']['factors']]
facts9=[parse(q,c,names) for q,e in s9['consistency_factorization']['factors']]
J=next(q for q in facts0 if len(q)==574);R=next(q for q in facts0 if len(q)==3829);S=next(q for q in facts9 if len(q)==3258)
assert any(q==J or q/J==1 for q in facts9 if len(q)==574)
L=parse(s0['equations'][0]['primitive_linear'],c,names)
polys={'T':T,'E':E,'J':J,'R':R,'S':S,'L':L}
two=fmpq_mpoly_ctx.get(['A','B'],ordering=Ordering.lex)
def specialize(f):
    dd={}
    for m,co in f.to_dict().items():dd[m[:2]]=dd.get(m[:2],0)+co*6**m[2]
    return two.from_dict(dd)
def coeff_degrees(f):
    n=f.degrees()[1];return [max((m[0] for m in f.to_dict() if m[1]==k),default=-10**6) for k in range(n,-1,-1)]
def resultant_degree_bound(f,g):
    df,dg=f.degrees()[1],g.degrees()[1];N=df+dg;fc=coeff_degrees(f);gc=coeff_degrees(g);neg=-10**6
    matrix=[]
    for j in range(dg):matrix.append([neg]*j+fc+[neg]*(N-j-len(fc)))
    for j in range(df):matrix.append([neg]*j+gc+[neg]*(N-j-len(gc)))
    best={0:0};trace=[]
    for row in matrix:
        new={}
        for mask,val in best.items():
            for j,v in enumerate(row):
                if mask>>j&1 or v==neg:continue
                mm=mask|1<<j;new[mm]=max(new.get(mm,neg),val+v)
        best=new;trace.append(len(best))
    return best[(1<<N)-1],matrix,trace
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'source_alignment':alignment,
     'shared_linear_rows':['row_2','row_3'],'names':names,'polynomials':{k:str(v) for k,v in polys.items()},'pairs':[]}
for a,b in [('E','J'),('E','R'),('E','S'),('E','L'),('J','L')]:
    f,g=polys[a],polys[b];bound,matrix,trace=resultant_degree_bound(f,g)
    sf,sg=specialize(f),specialize(g);res=sf.resultant(sg,'B')
    degree=int(res.degrees()[0]) if res else -1
    print('PAIR',a,b,'generic A-bound',bound,'special A-degree',degree,'Bdegrees',f.degrees()[1],g.degrees()[1],
          'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    out['pairs'].append({'pair':[a,b],'generic_A_bound':int(bound),'degree_matrix':matrix,'DP_widths':trace,
                         'special_resultant':str(res),'special_degree':degree,'bound_attained':degree==bound})
    raw=gzip.compress(json.dumps(out,separators=(',',':'),default=int).encode(),mtime=0);assert len(raw)<1900000
    (H/'runs/stage10_background_probe.json.gz').write_bytes(raw)
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise RuntimeError('Light RSS boundary')
print('DONE',round(time.time()-start,3),flush=True)
