# Last updated 2026-11-22 21:20 by X41 (Codex), structural assistant
"""Retain extra necessary plane resultants to refine off-support guard containers."""
import argparse,gzip,json,time,subprocess,resource
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--line',choices=['g_m16','g_m8','g_2','g_8'],required=True)
args=ap.parse_args();line=args.line;start=time.time()
d=json.loads(gzip.decompress((H/'runs'/('guard_rank_elim_'+line+'.json.gz')).read_bytes()))
old=json.loads(gzip.decompress((H/'runs'/('guard_plane_factors_'+line+'.json.gz')).read_bytes()))
names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,z=c.gens()
P=[parse(r['polynomial'],c,names) for r in d['necessary_polynomials']];Q=parse(d['common_gcd'],c,names)
first=[parse(f,c,names) for f,e in old['quotient_factorizations'][0]['factors']]
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'line':line,'names':names,
     'common':str(Q),'extra_resultants':[],'scope':'Each quotient is a necessary equation only on the off-support chart Q!=0; no additional background division.'}
def save():
    raw=(json.dumps(out,separators=(',',':'),default=int)+'\n').encode();packed=gzip.compress(raw,mtime=0)
    assert len(packed)<1900000;(H/'runs'/('guard_refine_plane_'+line+'.json.gz')).write_bytes(packed)
for i,j in [(1,2),(1,5),(2,6)]:
    if max(i,j)>=len(P):continue
    R=P[i].resultant(P[j],'B');assert R
    power=min(m[2] for m in R.to_dict());unit=z**power*R.leading_coefficient();N=R/unit
    quo,rem=divmod(N,Q);assert not rem and unit*Q*quo==R
    scalar,ff=quo.factor();prod=c.constant(scalar)
    for f,e in ff:prod*=f**e
    assert prod==quo
    gd=[str(f.gcd(quo)) for f in first]
    out['extra_resultants'].append({'pair':[i,j],'removed_z_unit':str(unit),'resultant':str(R),'quotient':str(quo),
                                  'scalar':str(scalar),'factors':[[str(f),int(e)] for f,e in ff],'first_factor_gcds':gd})
    rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print('PAIR',i,j,'factors',[(len(f),f.degrees(),int(e)) for f,e in ff],
          'gcd_degrees',[parse(q,c,names).degrees() for q in gd],'seconds',round(time.time()-start,3),'rss',rss,flush=True)
    save()
    if rss>200000:raise RuntimeError('Light RSS boundary; saved completed arithmetic')
print('DONE',line,'seconds',round(time.time()-start,3),flush=True)
