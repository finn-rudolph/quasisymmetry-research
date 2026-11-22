# Last updated 2026-11-22 16:31 by X41 (Codex), moving-family assistant
"""Exact conditional presentation after the proposed three low-normal formulas.
The formulas have not yet been proved necessary. No GB or resultant is run.
"""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from schur import parse_generic,primitive
HERE=Path(__file__).resolve().parent

def main():
    started=time.time();source=HERE/'runs'/'reduced_L11.json.gz'
    data=json.loads(gzip.decompress(source.read_bytes()))
    names=data['par'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    G=dict(zip(names,ctx.gens()));zero=ctx.constant(0);one=ctx.constant(1)
    h,g=G['h0'],G['g0'];a2=G['a2v']
    parse=lambda s:parse_generic(s,ctx,names)
    guard=h*g*(g+8*h)*(g+16*h)*(g-2*h)*(g-8*h)
    d=12*g
    vs=12*(8*a2+8*h**3-14*h*h*g+g**3+8*h-6*g)
    vr2=6*g*(g-4*h)
    N=3*g**4-18*h*g**3-18*h*h*g*g+180*h**3*g-96*h**4-16*g*g+108*h*g-96*h*h
    vr3=24*(g-4*h)*a2+N
    nums={'s0':d,'s1v':vs,'nr2':vr2,'nr3':vr3}
    def clean(f):
        if not f:return zero,one
        original=f
        while True:
            q=f.gcd(guard)
            if q.is_constant():break
            f=f/q
        f=primitive(f)
        factor=original/f
        assert not any(factor.degrees()[2:]),'removed nonparameter factor'
        return f,factor
    rows=[];substituted=[]
    for i,row in enumerate(data['residual']):
        raw=sum((parse(s)*nums[n] for n,s in row['r'].items()),zero)
        f,fac=clean(raw)
        rows.append({'stage':row['st'],'label':row['lab'],'f':f})
        substituted.append({'stage':row['st'],'label':row['lab'],'poly':str(f),'removed_parameter_factor':str(fac)})
    print('SUBSTITUTED rows',len(rows),'nonzero',sum(bool(r['f']) for r in rows),
          'max_terms',max(len(r['f']) for r in rows),'seconds',round(time.time()-started,3),flush=True)
    pivots=[]
    def homogeneous_substitute(f,j,num,den):
        if not f:return zero,0
        degree=int(f.degrees()[j])
        if not degree:return f,0
        pieces={}
        for m,c in f.to_dict().items():
            ex=list(m);k=ex[j];ex[j]=0
            if k not in pieces:pieces[k]={}
            pieces[k][tuple(ex)]=c
        out=sum((ctx.from_dict(terms)*num**k*den**(degree-k) for k,terms in pieces.items()),zero)
        assert out.degrees()[j]==0 if out else True
        return out,degree
    for k in range(4,8):
        name=f'a{k}v';j=names.index(name);stage=k+4
        options=[]
        for i,row in enumerate(rows):
            f=row['f']
            if row['stage']>stage or not f or f.degrees()[j]!=1:continue
            coeff=f.derivative(j)
            if any(coeff.degrees()[2:]):continue
            unit,_=clean(coeff)
            options.append((not unit.is_constant(),row['stage'],len(coeff),len(f),i,coeff))
        if not options:
            print('NO PARAMETER PIVOT',name,flush=True);break
        _,_,_,_,index,coeff=min(options,key=lambda x:x[:5])
        pivot=rows[index];rest=pivot['f']-coeff*G[name];num=-rest
        common=num.gcd(coeff);num=num/common;den=coeff/common
        normalized,_=clean(den);newguard=not normalized.is_constant()
        if newguard:guard*=normalized
        assert not any(den.degrees()[2:])
        p={'variable':name,'stage':pivot['stage'],'label':pivot['label'],'equation':str(pivot['f']),
           'numerator':str(num),'denominator':str(den),'new_guard':str(normalized) if newguard else None}
        print('PIVOT',name,pivot['stage'],pivot['label'],'num_terms',len(num),'den',den,
              'new_guard',p['new_guard'],flush=True)
        transforms=[]
        for row in rows:
            raw,power=homogeneous_substitute(row['f'],j,num,den)
            f,fac=clean(raw)
            transforms.append({'stage':row['stage'],'label':row['label'],'denominator_power':power,
                               'removed_parameter_factor':str(fac)})
            row['f']=f
        p['row_transforms']=transforms;pivots.append(p)
        print('AFTER',name,'nonzero',sum(bool(r['f']) for r in rows),'max_terms',max(len(r['f']) for r in rows),
              'seconds',round(time.time()-started,3),'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>204800:
            print('LIGHTWEIGHT_THRESHOLD_REACHED; retain and escalate to parent',flush=True);break
    residual=[]
    for row in rows:
        f=row['f']
        residual.append({'stage':row['stage'],'label':row['label'],'poly':str(f)})
    for stage in (9,10,11):
        unique={str(r['f']) for r in rows if r['stage']<=stage and r['f']}
        active=sorted({n for r in rows if r['stage']<=stage and r['f'] for n,e in zip(names,r['f'].degrees()) if e})
        print('FINAL STAGE',stage,'unique_nonzero',len(unique),'active',active,
              'degrees',sorted({r['f'].total_degree() for r in rows if r['stage']<=stage and r['f']}),flush=True)
        for i,s in enumerate(sorted(unique,key=len)):
            f=parse(s)
            a_degree=max(sum(m[2:]) for m in f.to_dict())
            print(' POLY',i,'terms',len(f),'a_degree',a_degree,'a2_degree',f.degrees()[2],
                  'a3_degree',f.degrees()[3],flush=True)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
         'scope':'Exact conditional presentation after low-normal candidate equations. Necessity of candidates is NOT proved.',
         'names':names,'prior_guards':data['guards'],'guard_product':str(guard),'low_denominator':str(d),
         'low_numerators':{n:str(f) for n,f in nums.items()},'substituted_rows':substituted,'pivots':pivots,'residual':residual}
    dest=HERE/'runs'/'candidate_presentation.json';text=json.dumps(out,separators=(',',':'))+'\n'
    if len(text.encode())>1900000:
        dest=Path(str(dest)+'.gz')
        with gzip.open(dest,'wt') as f:f.write(text)
    else:dest.write_text(text)
    print('DONE bytes',dest.stat().st_size,'sha256',hashlib.sha256(dest.read_bytes()).hexdigest(),'seconds',round(time.time()-started,3),flush=True)
    assert dest.stat().st_size<2000000
if __name__=='__main__':main()
