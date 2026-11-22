# Last updated 2026-11-22 17:45 by X41 (Codex), moving-family assistant
"""Direct ORIGINAL J times the g-only regular candidate normal map.
All substitution arithmetic is exact overQ; no Groebner computation.
"""
import gzip,hashlib,json,resource,subprocess,time
from fractions import Fraction
from pathlib import Path
from flint import fmpq,fmpq_mpoly_ctx,Ordering
from schur import parse_generic,primitive
HERE=Path(__file__).resolve().parent

def main():
    t=time.time();mp=HERE/'runs/candidate_regular.json';d=json.loads(mp.read_text())
    source=HERE/'prior/runs/J_L11.json.gz';j=json.loads(gzip.decompress(source.read_bytes()))
    names=d['names'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);h,g,x,y,b8=ctx.gens();zero,one=ctx.constant(0),ctx.constant(1)
    parse=lambda s:parse_generic(s,ctx,names)
    def laurent(row):
        num,den=parse(row['numerator']),parse(row['denominator']);ts=den.to_dict();assert len(ts)==1
        m,c=next(iter(ts.items()));assert not any(m[i] for i in range(len(m)) if i!=1)
        return num/c,int(m[1])
    backgrounds={n:laurent(row) for n,row in d['background_maps'].items()}
    normal={n:laurent(row) for n,row in d['normal_maps'].items()}
    par=['h0','g0']+j['avars'];ix=[j['names'].index(n) for n in par]
    av=[f'a{k}v' for k in range(4,9)];ai=[par.index(n) for n in av];products={}
    def image(terms):
        groups={};padding=0
        for key,c in terms.items():
            full=tuple(map(int,key.split(',')));m=tuple(full[k] for k in ix);co=Fraction(c)
            assert all(not e or k in ix for k,e in enumerate(full))
            powers=tuple(m[k] for k in ai);shift=sum(e*backgrounds[n][1] for n,e in zip(av,powers))
            padding=max(padding,shift-m[1]);groups.setdefault(powers,[]).append((m,fmpq(co.numerator,co.denominator),shift))
        result=zero
        for powers,ts in groups.items():
            if powers not in products:
                z=one
                for n,e in zip(av,powers):
                    if e:z*=backgrounds[n][0]**e
                products[powers]=z
            coeff={}
            for m,co,shift in ts:
                mm=(m[0],m[1]+padding-shift,m[2],m[3],0)
                assert min(mm)>=0;coeff[mm]=coeff.get(mm,fmpq(0))+co
            result+=ctx.from_dict(coeff)*products[powers]
        return result,padding
    def add(n,k,m,l):
        e=max(k,l);return n*g**(e-k)+m*g**(e-l),e
    rows=[]
    for stage,label,row in j['rows']:
        n,k=zero,0
        for col,terms in row.items():
            co,e=image(terms);nv,ne=normal[col];n,k=add(n,k,co*nv,e+ne)
        if n:
            common=min(int(m[1]) for m in n.to_dict());remove=min(k,common)
            if remove:n=n/g**remove;k-=remove
        else:k=0
        assert not n or n.degrees()[4]==0,('tail should annihilate original J identically',stage,label)
        rows.append({'stage':stage,'label':label,'numerator':str(n),'g_denominator_power':k,'terms':len(n)})
        if n:print('FORWARD',stage,label,'terms',len(n),'gden',k,flush=True)
        rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        if rss>204800 or time.time()-t>60:
            print('LIGHT_THRESHOLD: retain partial forward rows and escalate before further arithmetic',flush=True);break
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source_map_sha256':hashlib.sha256(mp.read_bytes()).hexdigest(),
         'source_original_J_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'names':names,'rows':rows,'complete':len(rows)==len(j['rows']),
         'identity':'(original J * regular normal vector)[row] = numerator/g^g_denominator_power after substituting the saved background maps',
         'scope':'Unreduced exact original-J forward identities on g!=0; no division byh or ratio guards. F/G membership of residual numerators is a separate check.',
         'elapsed_seconds':time.time()-t,'rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    text=json.dumps(out,separators=(',',':'))+'\n';dest=HERE/'runs/candidate_forward.json'
    if len(text.encode())>1900000:
        dest=Path(str(dest)+'.gz');dest.write_bytes(gzip.compress(text.encode()))
    else:dest.write_text(text)
    assert dest.stat().st_size<2000000
    print('DONE',dest.name,'bytes',dest.stat().st_size,'complete',out['complete'],'seconds',round(time.time()-t,3),'rss',out['rss_kb'],flush=True)

if __name__=='__main__':main()
