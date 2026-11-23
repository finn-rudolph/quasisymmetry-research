# Last updated 2026-11-22 20:52 by X41 (Codex), structural assistant
"""Exact necessary-plane resultants for the ORIGINAL zero-offset guard-line systems."""
import argparse,gzip,json,time,subprocess,itertools,resource
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
def run(line):
    start=time.time();d=json.loads(gzip.decompress((H/'runs'/('guard_offsets_'+line+'.json.gz')).read_bytes()))
    n=len(d['normal_names']);old=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex)
    names=['A','B','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,z=c.gens();seen=set();polys=[];records=[]
    def clean(f):
        power=min(m[2] for m in f.to_dict());unit=z**power*f.leading_coefficient();out=f/unit;assert unit*out==f
        return out,unit
    for rr in d['rows']:
        if not rr['constant_terms']:continue
        f=parse(rr['polynomial'],old,d['names']);raw=c.from_dict({m[n:]:co for m,co in f.to_dict().items() if not any(m[:n])})
        p,u=clean(raw);key=str(p)
        if key in seen:continue
        seen.add(key);polys.append(p);records.append({'source_index':rr['index'],'removed_z_unit':str(u),'polynomial':str(p)})
    order=sorted(range(len(polys)),key=lambda i:(len(polys[i]),polys[i].degrees()[1],i));results=[];tested=[];common=None;status='necessary resultants exhausted'
    for i,j in itertools.combinations(order,2):
        raw=polys[i].resultant(polys[j],'B')
        if not raw:continue
        R,u=clean(raw);assert R.degrees()[1]==0;prev=common;common=R if common is None else common.gcd(R)
        tested.append({'pair':[i,j],'terms':len(R),'degrees':list(R.degrees()),'changed_gcd':prev!=common})
        if prev!=common:results.append({'pair':[i,j],'removed_z_unit':str(u),'polynomial':str(R)})
        print('RES',line,i,j,'degrees',R.degrees(),'common',common.degrees(),'terms',len(common),'seconds',round(time.time()-start,3),flush=True)
        if common.degrees()[0]==0:
            status='GENERIC ZERO-OFFSET EMPTY: necessary plane gcd is a nonzero polynomial in z';break
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000 or time.time()-start>50:
            status='Light-work scheduling boundary; no generic-exclusion claim';break
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'line':line,'names':names,'guard':'z!=0',
         'source_polynomials':records,'B_resultants':results,'tested_resultants':tested,'plane_gcd':str(common),'status':status,
         'scope':'All polynomials are necessary original zero-offset equations. A nonzero z-only gcd gives the unit ideal over Q(z)[A] and excludes every geometric generic-z solution.'}
    payload=gzip.compress((json.dumps(out,separators=(',',':'),default=int)+'\n').encode(),mtime=0);assert len(payload)<2000000
    (H/'runs'/('guard_zero_offsets_'+line+'.json.gz')).write_bytes(payload)
    print('DONE',line,status,'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--line',choices=['all','g_m16','g_m8','g_2','g_8'],default='all');args=ap.parse_args()
    for line in ['g_m16','g_m8','g_2','g_8'] if args.line=='all' else [args.line]:run(line)
