# Last updated 2026-11-22 20:33 by X41 (Codex), structural assistant
"""Exact maximal minors of the guard-line offset linear consequences."""
import argparse,gzip,json,time,subprocess,itertools,resource
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
def determinant(M,c):
    n=len(M);ans=c.constant(0)
    for perm in itertools.permutations(range(n)):
        term=c.constant((-1)**sum(perm[i]>perm[j] for i in range(n) for j in range(i+1,n)))
        for i,j in enumerate(perm):term*=M[i][j]
        ans+=term
    return ans
def one(line,degree,products,max_minors=0):
    start=time.time();tag='guard_module_'+line+'_d'+str(degree)+('_prod' if products else '')
    d=json.loads(gzip.decompress((H/'runs'/(tag+'.json.gz')).read_bytes()))
    names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,z=c.gens();n=len(d['offset_names'])
    rows=[];seen=set()
    for row in d['linear_consequences']:
        R=[parse(s,c,names) for s in row['coefficients']]
        power=min(m[2] for p in R if p for m in p.to_dict());unit=z**power*next(p.leading_coefficient() for p in R if p)
        R=[p/unit for p in R];key=tuple(map(str,R))
        if key not in seen:seen.add(key);rows.append((row['id'],R,str(unit)))
    minors=[];common=None
    for ids in itertools.combinations(range(len(rows)),n):
        f=determinant([rows[i][1] for i in ids],c)
        if not f:continue
        common=f if common is None else common.gcd(f)
        minors.append({'rows':list(ids),'polynomial':str(f)})
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise RuntimeError('Light RSS bound')
        if max_minors and len(minors)>=max_minors:break
    factors=[]
    if common:
        unit,ff=common.factor();factors=[[str(p),int(e)] for p,e in ff]
        for row in minors:
            f=parse(row['polynomial'],c,names);row['quotient_by_gcd']=str(f/common);assert common*parse(row['quotient_by_gcd'],c,names)==f
        print('GCD',line,'factors',[(len(p),e,p.degrees()) for p,e in ff],flush=True)
    output={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'names':names,
            'line':line,'degree':degree,'products':products,'max_minors_limit':max_minors,'guard':'z!=0 only',
            'linear_rows':[{'id':lab,'coefficients':list(map(str,R)),'unit_removed':u} for lab,R,u in rows],
            'maximal_minors':minors,'gcd':str(common) if common else '0','gcd_factors':factors,
            'scope':'All displayed maximal minors are exact. Their common gcd is not asserted to define the entire rank-drop ideal.'}
    payload=gzip.compress((json.dumps(output,separators=(',',':'),default=int)+'\n').encode(),mtime=0);assert len(payload)<2000000
    (H/'runs'/(tag+('_rank_subset' if max_minors else '_rank')+'.json.gz')).write_bytes(payload)
    print('DONE',line,'unique rows',len(rows),'normal columns',n,'nonzero maximal minors',len(minors),
          'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--line',choices=['all','g_m16','g_m8','g_2','g_8'],default='all')
    ap.add_argument('--degree',type=int,choices=[2,3],default=2);ap.add_argument('--products',action='store_true')
    ap.add_argument('--max-minors',type=int,default=0);args=ap.parse_args()
    for line in ['g_m16','g_m8','g_2','g_8'] if args.line=='all' else [args.line]:one(line,args.degree,args.products,args.max_minors)
