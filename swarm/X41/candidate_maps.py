# Last updated 2026-11-22 17:30 by X41 (Codex), moving-family assistant
"""Cancel apparent high-normal poles after conditional background substitution.
No Groebner calculation and no reduction modulo F,G is used in this first pass.
"""
import gzip,hashlib,json,resource,subprocess,time
from fractions import Fraction
from pathlib import Path
from flint import fmpq,fmpq_mpoly_ctx,Ordering
from schur import parse_generic
HERE=Path(__file__).resolve().parent

def main():
    t0=time.time();cp=HERE/'runs/candidate_presentation.json';rp=HERE/'runs/reduced_L11.json.gz'
    c=json.loads(cp.read_text());r=json.loads(gzip.decompress(rp.read_bytes()))
    oldnames=r['par'];oldctx=fmpq_mpoly_ctx.get(oldnames,ordering=Ordering.lex)
    names=['h0','g0','a2v','a3v','a8v'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    zero,one=ctx.constant(0),ctx.constant(1);h,g,x,y,a8=ctx.gens()
    parse=lambda s:parse_generic(s,ctx,names)
    parseold=lambda s:parse_generic(s,oldctx,oldnames)
    bkg={};background_powers={};indices=[oldnames.index(f'a{k}v') for k in range(4,8)]
    for row in c['pivots']:
        denominator=parse(row['denominator']);terms=denominator.to_dict();assert len(terms)==1
        m,co=next(iter(terms.items()));assert not any(m[i] for i in range(len(m)) if i!=1)
        bkg[row['variable']]=(parse(row['numerator'])/co,int(m[1]))
    def normalize(num,den):
        if not num:return zero,one
        common=num.gcd(den);num=num/common;den=den/common
        lc=den.leading_coefficient();return num/lc,den/lc
    def add(a,b):
        na,da=a;nb,db=b;d=da.gcd(db)
        return na*(db/d)+nb*(da/d),da*(db/d)
    def mul(a,b):return a[0]*b[0],a[1]*b[1]
    def substitute(f):
        if not f:return zero,one
        groups={};padding=0
        for mon,co in f.to_dict().items():
            powers=tuple(int(mon[j]) for j in indices)
            shift=sum(k*bkg[f'a{i+4}v'][1] for i,k in enumerate(powers))
            padding=max(padding,shift-int(mon[1]))
            groups.setdefault(powers,[]).append((mon,co,shift))
        out=zero
        for powers,terms in groups.items():
            if powers not in background_powers:
                factor=one
                for i,k in enumerate(powers):
                    if k:factor*=bkg[f'a{i+4}v'][0]**k
                background_powers[powers]=factor
            dd={}
            for mon,co,shift in terms:
                mm=(int(mon[0]),int(mon[1])+padding-shift,int(mon[2]),int(mon[3]),int(mon[8]))
                assert min(mm)>=0;dd[mm]=dd.get(mm,fmpq(0))+co
            out+=ctx.from_dict(dd)*background_powers[powers]
        return normalize(out,g**padding)
    cache={}
    def image(s):
        if s not in cache:cache[s]=substitute(parseold(s))
        return cache[s]
    normal={n:normalize(parse(s),parse(c['low_denominator'])) for n,s in c['low_numerators'].items()}
    steps=[]
    for name,row in reversed(r['pivots']):
        numerator=(zero,one)
        for col,s in row['r'].items():
            if col!=name:numerator=add(numerator,mul(image(s),normal[col]))
        coeff=image(row['r'][name]);nn,nd=normalize(-numerator[0]*coeff[1],numerator[1]*coeff[0])
        normal[name]=(nn,nd)
        # Exact replay before any quotient by the conditional equations.
        check=add(mul((nn,nd),coeff),numerator);assert not check[0]
        dc,dfs=nd.factor();factors=[(str(f),int(e)) for f,e in dfs]
        record={'variable':name,'stage':row['st'],'label':row['lab'],'numerator_terms':len(nn),'denominator':str(nd),'denominator_factors':factors}
        steps.append(record)
        print('MAP',record,'seconds',round(time.time()-t0,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>204800 or time.time()-t0>60:
            print('LIGHT_THRESHOLD: partial exact maps retained; ask parent before more computation',flush=True);break
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','names':names,'source_candidate_sha256':hashlib.sha256(cp.read_bytes()).hexdigest(),
         'source_reduced_sha256':hashlib.sha256(rp.read_bytes()).hexdigest(),'background_maps':{n:{'numerator':str(f),'denominator':str(g**k)} for n,(f,k) in bkg.items()},
         'normal_maps':{n:{'numerator':str(num),'denominator':str(den)} for n,(num,den) in normal.items()},'steps':steps,
         'complete':set(normal)==set(r['cols']),'scope':'Exact unreduced rational maps after candidate substitution; no F/G reduction and no all-guard extension asserted until original-J forward identities checked.',
         'elapsed_seconds':time.time()-t0,'rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    text=json.dumps(out,separators=(',',':'))+'\n';dest=HERE/'runs/candidate_maps.json'
    if len(text.encode())>1900000:
        dest=Path(str(dest)+'.gz');dest.write_bytes(gzip.compress(text.encode()))
    else:dest.write_text(text)
    assert dest.stat().st_size<2000000
    print('DONE',dest.name,'bytes',dest.stat().st_size,'complete',out['complete'],'background-products',len(background_powers),'coefficient-images',len(cache),flush=True)

if __name__=='__main__':main()
