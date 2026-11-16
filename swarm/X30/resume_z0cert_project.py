"""Additional modular projection pairs for the transformed Z0 necessary system.

These are exact finite-field calculations only. Common y=0,1 factors are
removed because those are already original guards. No Q certificate implied.
"""
import argparse,gzip,json,time
from pathlib import Path
from flint import fmpz_mod_mpoly_ctx,fmpz_mod_mpoly
ap=argparse.ArgumentParser();ap.add_argument('--pairs',default='013_014,013_023,014_023');ap.add_argument('--prime',type=int,default=32003);args=ap.parse_args()
base=Path('swarm/X30/runs');start=time.time();C=fmpz_mod_mpoly_ctx.get(['y','a'],args.prime,ordering='lex');y,a=C.gens()
fs={}
for t in sorted(set(['012','013','014','023','015']+[v for pair in args.pairs.split(',') for v in pair.split('_')])):
    d=json.load(gzip.open(base/('resume_z0cert_scaled_'+t+'.json.gz'),'rt'));fs[t]=fmpz_mod_mpoly(d['resultant'],C)
old=json.load(open(base/'cert_z0_projected_gcd_with_015.json'));common=fmpz_mod_mpoly(old['remaining'],C) if args.prime==32003 else None
records=[]
for pair in args.pairs.split(','):
    s,t=pair.split('_');R=fs[s].resultant(fs[t],'a');assert R
    raw=str(R);powers=[]
    for u in [y,y-1]:
        k=0
        while R:
            q,r=divmod(R,u)
            if r:break
            R=q;k+=1
        powers.append(k)
    common=R if common is None else common.gcd(R)
    rec={'pair':pair,'prime':args.prime,'raw_resultant':raw,'removed_y_y1':powers,'normalized':str(R),'common':str(common),
         'common_factorization':str(common.factor()),'seconds':time.time()-start}
    blob=gzip.compress(json.dumps(rec).encode(),mtime=0);assert len(blob)<1900000
    (base/('resume_z0cert_projection_'+pair+'_p'+str(args.prime)+'.json.gz')).write_bytes(blob);records.append({k:v for k,v in rec.items() if k not in ['raw_resultant','normalized']})
    print('PROJECTION',pair,'removed',powers,'degree',R.degrees(),'common',common.degrees(),str(common.factor()),'seconds',time.time()-start,flush=True)
(base/('resume_z0cert_projections_p'+str(args.prime)+'.json')).write_text(json.dumps(records,indent=2))
