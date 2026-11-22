# Last updated 2026-11-22 18:17 by X41 (Codex), structural assistant
"""Exact univariate Bezout witness for the two degree104 line norms."""
import argparse,gzip,json,subprocess,time,resource,hashlib
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_poly,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--ratio2',action='store_true');ap.add_argument('--hzero-original',action='store_true');args=ap.parse_args()
assert not (args.ratio2 and args.hzero_original)
source='guard_hzero_original' if args.hzero_original else ('guard_ratio2' if args.ratio2 else 'gamma_minus6')
tag='gamma_hzero_original_normbezout' if args.hzero_original else ('gamma_ratio2_normbezout' if args.ratio2 else 'gamma_minus6_normbezout')
d=json.loads(gzip.decompress((H/'runs'/(source+'.json.gz')).read_bytes()))
c=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex);start=time.time()
def univ(s):
    p=parse(s,c,d['names']);assert not any(p.degrees()[:2])
    values=[0]*(p.degrees()[2]+1)
    for mon,co in p.to_dict().items():values[mon[2]]=co
    return fmpq_poly(values)
N=[univ(r['norm']) for r in d['rows']]
C=univ(d['norm_gcd']) if (args.ratio2 or args.hzero_original) else univ(d['graph_Q8'])**6
q0,r0=divmod(N[0],C);q1,r1=divmod(N[1],C);assert not r0 and not r1
g,s,t=q0.xgcd(q1);assert g==1 and s*q0+t*q1==1
assert s*N[0]+t*N[1]==C
record={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),
        'variable':'x in the stored polynomial strings denotes z',
        'norm_quotients':[str(q0),str(q1)],'bezout':[str(s),str(t)],'target_gcd':str(C),
        'identity':'bezout[0]*norm0 + bezout[1]*norm1 = target_gcd',
        'scope':'Exact polynomial identity over Q[z], no parameter localization.'}
payload=gzip.compress((json.dumps(record,separators=(',',':'))+'\n').encode(),mtime=0)
if len(payload)<2000000:
    (H/'runs'/(tag+'.json.gz')).write_bytes(payload)
else:
    shards=[]
    for key in ['norm_quotients','bezout']:
        for i,value in enumerate(record.pop(key)):
            for j,begin in enumerate(range(0,len(value),1700000)):
                name=tag+'_'+key+'_'+str(i)+'_'+str(j)+'.txt.gz'
                chunk=gzip.compress(value[begin:begin+1700000].encode(),mtime=0)
                assert len(chunk)<2000000
                (H/'runs'/name).write_bytes(chunk)
                shards.append({'key':key,'index':i,'part':j,'file':name,'sha256':hashlib.sha256(chunk).hexdigest()})
    record['string_shards']=shards
    payload=gzip.compress((json.dumps(record,separators=(',',':'))+'\n').encode(),mtime=0)
    (H/'runs'/(tag+'.json.gz')).write_bytes(payload)
print('VERIFIED exact Bezout identity; quotient degrees',q0.degree(),q1.degree(),
      'multiplier degrees',s.degree(),t.degree(),'bytes',len(payload),
      'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
