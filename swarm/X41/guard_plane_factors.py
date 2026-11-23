# Last updated 2026-11-22 21:07 by X41 (Codex), structural assistant
"""Factor the necessary off-support plane equations before forming smaller resultants."""
import argparse,gzip,json,time,subprocess,resource
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--line',choices=['all','g_m16','g_m8','g_2','g_8'],default='all');args=ap.parse_args()
def run(line):
    start=time.time();d=json.loads(gzip.decompress((H/'runs'/('guard_rank_elim_'+line+'.json.gz')).read_bytes()))
    c=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex);Q=parse(d['common_gcd'],c,d['names']);records=[]
    for i,row in enumerate(d['B_resultants']):
        f=parse(row['polynomial'],c,d['names']);u=f/Q;assert Q*u==f
        scalar,ff=u.factor();reconstructed=c.constant(scalar)
        for fac,e in ff:reconstructed*=fac**e
        assert reconstructed==u
        records.append({'index':i,'quotient':str(u),'scalar':str(scalar),'factors':[[str(q),int(e)] for q,e in ff]})
        print('FACTORS',line,i,[(len(q),int(e),q.degrees()) for q,e in ff],'seconds',round(time.time()-start,3),flush=True)
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise RuntimeError('Light RSS boundary')
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'line':line,'names':d['names'],
         'common':str(Q),'quotient_factorizations':records,'scope':'Exact factor products of necessary off-support equations; no factor is divided from a solution condition.'}
    data=gzip.compress((json.dumps(out,separators=(',',':'),default=int)+'\n').encode(),mtime=0);assert len(data)<2000000
    (H/'runs'/('guard_plane_factors_'+line+'.json.gz')).write_bytes(data)
    print('DONE',line,'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
for line in ['g_m16','g_m8','g_2','g_8'] if args.line=='all' else [args.line]:run(line)
