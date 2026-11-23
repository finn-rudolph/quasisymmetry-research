# Last updated 2026-11-22 21:53 by X41 (Codex)
"""Necessary full rank-drop supports on the two B-module content curves."""
import argparse,gzip,hashlib,itertools,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from rur_newton import write_checkpoint
HERE=Path(__file__).resolve().parent
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--curve',choices=('r3','H'),required=True)
    ap.add_argument('--prepare-only',action='store_true');ap.add_argument('--light-mb',type=int,default=200)
    a=ap.parse_args();start=time.monotonic();names=['A','B','t'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,t=c.gens()
    oldnames=['A','B','r','z'];old=fmpq_mpoly_ctx.get(oldnames,ordering=Ordering.lex)
    r,z=(c.constant(3),t) if a.curve=='r3' else (t,24-7*t)
    factors=[t] if a.curve=='r3' else [t,t+8,t+16,t-2,t-8,24-7*t]
    def specialize(s):
        f=parse(s,old,oldnames);out=c.constant(0)
        for m,q in f.to_dict().items():out+=q*A**int(m[0])*B**int(m[1])*r**int(m[2])*z**int(m[3])
        return out
    def clean(f):
        unit=c.constant(1)
        if not f:return f,unit
        for u in factors:
            while True:
                q,rem=divmod(f,u)
                if rem:break
                f=q;unit*=u
        q=f.leading_coefficient();return f/q,unit*q
    src=HERE/'runs/scaled_offset_module_cubic.json.gz';d=json.loads(gzip.decompress(src.read_bytes()))
    M=[[specialize(s) for s in v['coefficients']] for v in d['linear_consequences']]
    short=HERE/'runs/scaled_offset_short.json.gz';K=clean(specialize(json.loads(gzip.decompress(short.read_bytes()))['K']))[0]
    td=HERE/'runs/scaled_offset_T.json.gz';T=specialize(json.loads(gzip.decompress(td.read_bytes()))['T'])
    def det(x,y,w):return x[0]*(y[1]*w[2]-y[2]*w[1])-x[1]*(y[0]*w[2]-y[2]*w[0])+x[2]*(y[0]*w[1]-y[1]*w[0])
    options=[];seen=set()
    for ids in itertools.combinations(range(len(M)),3):
        f=det(*(M[i] for i in ids))
        quotient,rem=divmod(f,K);q,unit=clean(rem)
        if not q or str(q) in seen:continue
        seen.add(str(q));options.append((len(q),tuple(map(int,q.degrees())),ids,q,quotient,unit))
    options.sort(key=lambda rec:rec[:3]);chosen=options[:5]
    for omitted in (0,1):
        v=next((v for v in options if omitted not in v[2]),None)
        if v and v not in chosen:chosen.append(v)
    polys=[K]+[v[3] for v in chosen]
    records=[{'rows':list(v[2]),'polynomial':str(v[3]),'K_quotient':str(v[4]),'removed_unit':str(v[5])} for v in chosen]
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
      'curve':a.curve,'names':names,'parameter_maps':{'r':str(r),'z':str(z)},'original_guard_factors':list(map(str,factors)),
      'source_hashes':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (src,short,td)},'matrix':[[str(p) for p in row] for row in M],
      'K':str(K),'T':str(T),'necessary_polynomials':records,'resultants':[],
      'scope':'Original rank drop implies all stored minors and necessary resultants. No scalar resonance exclusion from generic ranks alone.'}
    dest=HERE/'runs'/f'exceptional_rank_curve_{a.curve}.json.gz'
    write_checkpoint(dest,out)
    print('PREPARED',a.curve,'selected',[(len(p),tuple(map(int,p.degrees()))) for p in polys],flush=True)
    if a.prepare_only:return
    if a.light_mb:
        soft,hard=resource.getrlimit(resource.RLIMIT_AS);resource.setrlimit(resource.RLIMIT_AS,(min(soft,a.light_mb*1024**2),hard))
    common=None
    for i,j in itertools.combinations(range(len(polys)),2):
        print('RESULTANT_START',i,j,flush=True)
        raw=polys[i].resultant(polys[j],'B')
        if not raw:continue
        R,u=clean(raw);previous=common;common=R if common is None else common.gcd(R)
        if common!=previous:out['resultants'].append({'pair':[i,j],'polynomial':str(R),'removed_unit':str(u)})
        out['common_gcd']=str(common)
        rem=common;power=0
        while True:
            q,rr=divmod(rem,T)
            if rr:break
            power+=1;rem=q
        out['T_multiplicity_in_gcd']=power;out['gcd_after_T']=str(rem)
        out['updated']=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)'
        write_checkpoint(dest,out)
        print('RESULTANT',i,j,'terms',len(R),'gcd_degrees',tuple(map(int,common.degrees())),'T_power',power,
              'rest_degrees',tuple(map(int,rem.degrees())),'seconds',round(time.monotonic()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
        if rem.degrees()[0]<=0:
            out['off_T_rankdrop_has_finite_parameter_projection']=True
            out['reason']='After removing T from all necessary plane resultants their common irreducible factors are parameter-only. Their common A,t zero set has only finitely many parameter values.'
            write_checkpoint(dest,out);break
    print('COMPLETE',a.curve,'seconds',round(time.monotonic()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
if __name__=='__main__':main()
