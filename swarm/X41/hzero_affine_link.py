# Last updated 2026-11-22 20:04 by X41 (Codex), moving-family assistant
"""Substitute candidate S,N in the independently reduced originalh0 affine model."""
import gzip,hashlib,json,resource,subprocess,time
from fractions import Fraction
from pathlib import Path
from flint import fmpq,fmpq_mpoly_ctx,Ordering
from schur import parse_generic,primitive
HERE=Path(__file__).resolve().parent

def main():
    started=time.time();source=HERE/'runs/hzero_affine_probe.json.gz';d=json.loads(gzip.decompress(source.read_bytes()))
    names=['g0','a2v','a3v'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);g,x,y=ctx.gens();zero,one=ctx.constant(0),ctx.constant(1)
    oc=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex);parseold=lambda s:parse_generic(s,oc,d['names'])
    maps={'tau':(g,0),'S':(8*x+g**3-6*g,1),'N':(-8*x-g**3/2+7*g,1),'a2v':(x,0),'a3v':(y,0)}
    def clean(n,e):
        if not n:return zero,0
        k=min(e,min(int(m[0]) for m in n.to_dict()))
        return n/g**k,e-k
    def subst(text):
        f=parseold(text)
        if not f:return zero,0
        active=[(j,n) for j,n in enumerate(d['names']) if f.degrees()[j]>0]
        assert all(n in maps for j,n in active),('unmapped',[(j,n) for j,n in active if n not in maps])
        E=max(sum(int(m[j])*maps[n][1] for j,n in active) for m in f.to_dict())
        powers={(n,0):one for j,n in active};out=zero
        for m,c in f.to_dict().items():
            den=sum(int(m[j])*maps[n][1] for j,n in active);term=ctx.constant(c)*g**(E-den)
            for j,n in active:
                k=int(m[j])
                if (n,k) not in powers:powers[n,k]=maps[n][0]**k
                term*=powers[n,k]
            out+=term
        return clean(out,E)
    reg=json.loads((HERE/'runs/candidate_regular.json').read_text());rn=reg['names'];rc=fmpq_mpoly_ctx.get(rn,ordering=Ordering.lex)
    def h0(text):
        f=parse_generic(text,rc,rn);out={}
        for m,c in f.to_dict().items():
            if m[0] or m[4]:continue
            key=(int(m[1]),int(m[2]),int(m[3]));out[key]=out.get(key,fmpq(0))+c
        return ctx.from_dict(out)
    pivots=[]
    for row in d['pivots']:
        cn,ce=subst(row['constant']);dn,de=subst(row['coefficient'])
        nn=-cn*g**de;dd=dn*g**ce;common=nn.gcd(dd);nn=nn/common;dd=dd/common
        ts=dd.to_dict();assert len(ts)==1;mon,co=next(iter(ts.items()));assert not any(mon[1:])
        nn=nn/co;e=int(mon[0]);maps[row['variable']]=(nn,e)
        cand=reg['background_maps'][row['variable']];candidate_num=h0(cand['numerator']);candidate_den=h0(cand['denominator'])
        diff=nn*candidate_den-candidate_num*g**e
        pivots.append({'variable':row['variable'],'source_label':row['label'],'numerator':str(nn),'denominator':str(g**e),
                       'candidate_numerator':str(candidate_num),'candidate_denominator':str(candidate_den),'difference_numerator':str(diff)})
        print('PIVOT',row['variable'],'terms',len(nn),'den',g**e,'difference_terms',len(diff),'difference_degreeXY',max((m[1]+m[2] for m in diff.to_dict()),default=-1),flush=True)
    rows=[];unique={}
    for row in d['rows']:
        n,e=subst(row['polynomial']);p=primitive(n)
        rows.append({'labels':row['labels'],'numerator':str(n),'g_denominator_power':e,'primitive':str(p)})
        if p:unique.setdefault(str(p),[]).extend(row['labels'])
    print('RESIDUALS',len(rows),'unique_nonzero',len(unique),'stats',[(len(parse_generic(s,ctx,names)),max(m[1]+m[2] for m in parse_generic(s,ctx,names).to_dict())) for s in unique],flush=True)
    fg=json.loads((HERE/'runs/candidate_forward_reduce.json').read_text())
    targets={'F0':str(h0(fg['F'])),'G0':str(h0(fg['G']))}
    targets.update({r['label']:str(h0(r['H'])) for r in fg['nonzero_remainders']})
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'names':names,
         'S':{'numerator':str(maps['S'][0]),'denominator':'g0'},'N':{'numerator':str(maps['N'][0]),'denominator':'g0'},
         'background_pivots':pivots,'residual_rows':rows,'unique_residuals':[{'polynomial':s,'labels':labs} for s,labs in unique.items()],
         'candidate_targets':targets,'elapsed_seconds':time.time()-started,'rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
         'scope':'Exact substitutions only. Nonzero background-map differences need ideal membership checks; equality/coverage is not inferred from sharedlowformulas.'}
    dest=HERE/'runs/hzero_affine_link.json';dest.write_text(json.dumps(out,separators=(',',':'))+'\n');assert dest.stat().st_size<2000000
    print('DONE bytes',dest.stat().st_size,'seconds',round(time.time()-started,3),'rss',out['rss_kb'],flush=True)

if __name__=='__main__':main()
