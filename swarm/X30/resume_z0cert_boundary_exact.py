"""Exact Q gcds at the only nonguard projected candidates y=3,-2."""
import gzip,json,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
b=Path('swarm/X30/runs');C=fmpq_mpoly_ctx.get(['y','a'],ordering='lex');y,a=C.gens();start=time.time();tags=['012','013','014','023','015','123']
Fs={tag:fmpq_mpoly(json.load(gzip.open(b/('resume_z0cert_scaled_'+tag+'.json.gz'),'rt'))['resultant'],C) for tag in tags}
out={}
for y0 in [3,-2,0,1]:
    polys={};common=None;degrees={}
    for tag,f in Fs.items():
        d={}
        for m,c in zip(f.monoms(),f.coeffs()):
            key=(0,int(m[1]));d[key]=d.get(key,0)+c*y0**int(m[0])
        z=C.from_dict(d);polys[tag]=z;common=z if common is None else common.gcd(z);degrees[tag]=int(z.degrees()[1]) if z else -1
    guard=a*(1+a*(y0-2))*(1+a*(y0-4))*(1-a*(y0+2))
    factorization=common.factor();excluded=False
    if y0 in [3,-2]:
        assert common
        for f,k in factorization[1]:assert guard%f==0
        excluded=True
    out[str(y0)]={'specialized_degrees':degrees,'gcd':str(common),'factors':str(factorization),'guard':str(guard),'all_common_roots_forbidden':excluded,'specialized_polynomials':{k:str(v) for k,v in polys.items()}}
    print('EXACT_BOUNDARY',y0,'gcd',str(factorization),'degrees',degrees,'excluded',excluded,'seconds',time.time()-start,flush=True)
data=gzip.compress(json.dumps(out).encode(),mtime=0);assert len(data)<1900000;(b/'resume_z0cert_boundary_exact.json.gz').write_bytes(data)
