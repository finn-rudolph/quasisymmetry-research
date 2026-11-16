"""Additional exact necessary resultants retaining pressure consistency.

Res_p(F,E0+cE1)=0 is necessary whenever the original common pressure
annihilates both augmented minors. Normalization removes original guards only.
"""
import argparse,gzip,json,math,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
ap=argparse.ArgumentParser();ap.add_argument('--pair',default='012_013');ap.add_argument('--coefficients',default='1,2,3');args=ap.parse_args()
b=Path('swarm/X30/runs');start=time.time();C=fmpq_mpoly_ctx.get(['p','y','x'],ordering='lex');p,y,x=C.gens()
ds=[json.load(gzip.open(b/('cert_z0_minor_'+t+'.json.gz'),'rt')) for t in args.pair.split('_')];F=fmpq_mpoly(ds[0]['F'],C);assert F==fmpq_mpoly(ds[1]['F'],C)
E=[fmpq_mpoly(d['minor'],C) for d in ds];guards=[fmpq_mpoly(s,C) for s in ds[0]['guards']]
for coefficient in map(int,args.coefficients.split(',')):
    minor=E[0]+coefficient*E[1];R=F.resultant(minor,'p');original=R;removed=[]
    for unit in guards:
        k=0
        while R:
            q,r=divmod(R,unit)
            if r:break
            R=q;k+=1
        removed.append(k)
    den=math.lcm(*(int(c.denominator) for c in R.coeffs()));content=math.gcd(*(abs(int(c*den)) for c in R.coeffs()))
    scale=C.constant(den)/C.constant(content);R*=scale;restore=R/scale
    for u,k in zip(guards,removed):restore*=u**k
    assert restore==original
    rec={'pair':args.pair,'coefficient':coefficient,'F':str(F),'minor':str(minor),'resultant':str(R),
         'guards':list(map(str,guards)),'removed_guard_powers':removed,'multiplier':str(scale),'seconds':time.time()-start}
    tag='combo'+args.pair.replace('_','')+'c'+str(coefficient);blob=gzip.compress(json.dumps(rec).encode(),mtime=0);assert len(blob)<1900000
    (b/('cert_z0_minor_'+tag+'.json.gz')).write_bytes(blob)
    print('EXACT_PRESSURE_COMBO',tag,'degrees',R.degrees(),'terms',len(R),'seconds',time.time()-start,flush=True)
