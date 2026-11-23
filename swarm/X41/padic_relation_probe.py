# Last updated 2026-11-22 18:22 by X41 (Codex)
"""Small LLL relation discovery only; finite congruence is not algebraic proof."""
import hashlib,json,math,resource,subprocess,time
from pathlib import Path
from flint import fmpz_mat
H=Path(__file__).resolve().parent
start=time.time();src=H/'runs'/'hensel_rational_probe.json';d=json.loads(src.read_text())
M=d['modulus'];height=10**6;reports=[]
for name in ['r','z','A','B','h_squared','g_squared']:
    value=d['coordinate_residues'][name];candidates=[];seen=set()
    for degree in range(2,13):
        rows=[[M]+[0]*degree]
        for k in range(1,degree+1):
            row=[-pow(value,k,M)]+[0]*degree;row[k]=1;rows.append(row)
        reduced=fmpz_mat(rows).lll()
        shortest=None
        for i in range(degree+1):
            v=[int(reduced[i,j]) for j in range(degree+1)]
            assert sum(a*pow(value,j,M) for j,a in enumerate(v))%M==0
            shortest=min(shortest,max(map(abs,v))) if shortest is not None else max(map(abs,v))
            if max(map(abs,v))>height:continue
            while v and not v[-1]:v.pop()
            if len(v)<2:continue
            content=math.gcd(*v);v=[a//content for a in v]
            if v[-1]<0:v=[-a for a in v]
            if tuple(v) in seen:continue
            # Primitive rescaling is only valid modulo M when content is a unit.
            if math.gcd(content,M)!=1:continue
            assert sum(a*pow(value,j,M) for j,a in enumerate(v))%M==0
            seen.add(tuple(v));candidates.append({'coefficients':v,'degree':len(v)-1,'height':max(map(abs,v))})
        reports.append({'coordinate':name,'search_degree':degree,'smallest_LLL_vector_height':shortest})
    print('COORDINATE',name,'small_relation_candidates',candidates,flush=True)
    for c in candidates:reports.append({'coordinate':name,'candidate':c,'status':'UNPROVED relation from finite congruence; exact equation check required'})
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
     'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'modulus_exponent':64,'max_degree':12,'height_filter':height,
     'reports':reports,'scope':'LLL discovery only. Absence of a short LLL output is not an exhaustive no-polynomial certificate or a degree bound.'}
(H/'runs'/'padic_relation_probe.json').write_text(json.dumps(out,indent=2)+'\n')
print('DONE seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
