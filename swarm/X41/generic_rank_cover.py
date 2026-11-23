# Last updated 2026-11-22 21:47 by X41 (Codex)
"""Small exact anchored minors for a finite cover of generic rank drop.

Preparation only by default. An explicit resultant is a necessary equation;
its contents, leading coefficients and every removed parameter unit are kept.
"""
import argparse,gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from rur_newton import write_checkpoint
HERE=Path(__file__).resolve().parent
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--resultant-index',type=int);ap.add_argument('--light-mb',type=int,default=200);a=ap.parse_args();start=time.monotonic()
    names=['A','B','r','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,r,z=c.gens()
    src=HERE/'runs/scaled_offset_module_cubic.json.gz';d=json.loads(gzip.decompress(src.read_bytes()))
    rows=[[parse(s,c,names) for s in v['coefficients']] for v in d['linear_consequences']]
    ks=HERE/'runs/scaled_offset_short.json.gz';kd=json.loads(gzip.decompress(ks.read_bytes()));K=parse(kd['K'],c,names)
    units=[r,z,r+8,r+16,r-2,r-8]
    def det(v):
        x,y,w=v;return x[0]*(y[1]*w[2]-y[2]*w[1])-x[1]*(y[0]*w[2]-y[2]*w[0])+x[2]*(y[0]*w[1]-y[1]*w[0])
    records=[]
    for j in range(2,len(rows)):
        f=det([rows[0],rows[1],rows[j]])
        if not f:continue
        unit=c.constant(1)
        for u in units:
            while True:
                q,rem=divmod(f,u)
                if rem:break
                f=q;unit*=u
        lc=f.leading_coefficient();f/=lc;unit*=lc
        common=f.gcd(K);rec={'row_index':j,'row_id':d['linear_consequences'][j]['id'],'minor':str(f),'removed_unit':str(unit),
          'terms':len(f),'degrees':list(map(int,f.degrees())),'gcd_with_K':str(common),'gcd_terms':len(common),'multiple_of_K':not bool(f%K)}
        records.append(rec);print('MINOR',j,rec['row_id'],'terms',rec['terms'],'degrees',rec['degrees'],'gcd_terms',rec['gcd_terms'],'Kmultiple',rec['multiple_of_K'],flush=True)
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
      'source_hashes':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (src,ks)},'names':names,'anchor_rows':[0,1],
      'K':str(K),'minors':records,'scope':'Necessary rank-drop minors; no completeness or generic dimension inferred.'}
    write_checkpoint(HERE/'runs/generic_rank_cover_minors.json.gz',out)
    if a.resultant_index is not None:
        rec=next(v for v in records if v['row_index']==a.resultant_index);f=parse(rec['minor'],c,names)
        if a.light_mb:
            soft,hard=resource.getrlimit(resource.RLIMIT_AS);resource.setrlimit(resource.RLIMIT_AS,(min(soft,a.light_mb*1024**2),hard))
            print('LIGHT_RESOURCE_SCOPE_MB',a.light_mb,'Any interruption requires larger continuation; not a result.',flush=True)
        print('RESULTANT_STARTED',a.resultant_index,flush=True)
        R=K.resultant(f,'B');assert R
        print('RESULTANT_DONE','terms',len(R),'degrees',list(map(int,R.degrees())),'seconds',round(time.monotonic()-start,3),flush=True)
        td=json.loads(gzip.decompress((HERE/'runs/scaled_offset_T.json.gz').read_bytes()));T=parse(td['T'],c,names)
        multiplicity=0;part=R
        while True:
            q,rem=divmod(part,T)
            if rem:break
            part=q;multiplicity+=1
        print('T_MULTIPLICITY',multiplicity,'residual_terms',len(part),'residual_degrees',list(map(int,part.degrees())),flush=True)
        out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
          'source_minors_hash':hashlib.sha256((HERE/'runs/generic_rank_cover_minors.json.gz').read_bytes()).hexdigest(),
          'row_index':a.resultant_index,'resultant':str(R),'T_multiplicity':multiplicity,'residual':str(part),
          'scope':'Exact necessary A-parameter resultant; all factors retained. No root classification from gcd alone.'}
        write_checkpoint(HERE/'runs'/f'generic_rank_cover_resultant_{a.resultant_index}.json.gz',out)
    print('COMPLETE','seconds',round(time.monotonic()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
if __name__=='__main__':main()
