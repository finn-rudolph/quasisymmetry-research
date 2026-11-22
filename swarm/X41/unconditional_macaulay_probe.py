# Last updated 2026-11-22 17:51 by X41 (Codex)
"""Unconditional stage11 support census and bounded light modular rank probe.
No GB and no candidate normal formulas. Full symbolic support is retained.
"""
import argparse,gzip,hashlib,itertools,json,resource,subprocess,time
from pathlib import Path
from fractions import Fraction
from flint import fmpq_mpoly_ctx,nmod_mat,Ordering
from schur import parse_generic
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--maxdegree',type=int,default=9)
ap.add_argument('--maxcols',type=int,default=900);args=ap.parse_args()
start=time.time();src=H/'runs'/'scaled_affine11.json.gz';raw=src.read_bytes();d=json.loads(gzip.decompress(raw))
names=d['names'];assert names==['S','R2','R3','A','B','r','z']
c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);p=65521;rows=[]
for row in d['rows']:
    f=parse_generic(row['polynomial'],c,names);coeffs={};support=set()
    for m,co in f.to_dict().items():
        mon=tuple(map(int,m[:5]));support.add(mon);q=Fraction(str(co));assert q.denominator%p
        val=q.numerator*pow(q.denominator,-1,p)*pow(6,int(m[5]),p)%p
        coeffs[mon]=(coeffs.get(mon,0)+val)%p
    rows.append((support,coeffs,max(map(sum,support))))
def mons(n,degree):
    if n==0:
        if degree==0:yield ()
    else:
        for j in range(degree+1):
            for rest in mons(n-1,degree-j):yield (j,)+rest
reports=[]
print('SOURCE',len(rows),'degrees',[v[2] for v in rows],flush=True)
for degree in range(5,args.maxdegree+1):
    definitions=[];support=set()
    for i,(ss,co,dd) in enumerate(rows):
        for size in range(degree-dd+1):
            for mult in mons(5,size):
                definitions.append((i,mult))
                support.update(tuple(x+y for x,y in zip(m,mult)) for m in ss)
    support=sorted(support);report={'degree':degree,'rows':len(definitions),'columns':len(support)}
    print('SUPPORT',report,'seconds',round(time.time()-start,3),flush=True)
    if len(support)<=args.maxcols and len(definitions)>=len(support) and support:
        ix={m:j for j,m in enumerate(support)};matrix=[]
        for i,mult in definitions:
            rr=[0]*len(support)
            for m,co in rows[i][1].items():rr[ix[tuple(x+y for x,y in zip(m,mult))]]=co
            matrix.append(rr)
        M=nmod_mat(matrix,p);rank=M.rank();report['rank_mod65521_r6_z1']=rank
        unit=[0]*len(support);unit[ix[(0,0,0,0,0)]]=1
        augmented=nmod_mat(matrix+[unit],p);arank=augmented.rank()
        report['constant_in_rowspan_mod65521']=arank==rank
        print('RANK',rank,'of',len(support),'seconds',round(time.time()-start,3),
              'constant_member',arank==rank,'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
        del matrix,M,augmented
    reports.append(report)
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
     'source_sha256':hashlib.sha256(raw).hexdigest(),'reports':reports,
     'scope':'Support counts and modular ranks only. A full-support nonzero minor could give a Q polynomial determinant certificate; no such certificate is inferred from deficient ranks.'}
(H/'runs'/'unconditional_macaulay_probe.json').write_text(json.dumps(out,indent=2)+'\n')
print('DONE seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
