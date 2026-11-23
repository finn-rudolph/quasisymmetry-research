# Last updated 2026-11-22 20:24 by X41 (Codex), moving-family assistant
"""Polynomial quadratic-column elimination with NO background normalization.

Every retained linear consequence is valid even at C=0. Exact gcds in
multiplier selection only construct polynomial row operations. Removed
contents are products of already inverted parameter factors.
"""
import argparse, gzip, hashlib, json, resource, subprocess, time
from pathlib import Path
from flint import fmpq_mpoly_ctx, Ordering
from affine_reduce import parse
HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--no-products',action='store_true')
    ap.add_argument('--tag',default='scaled_offset_module');ap.add_argument('--first-column',type=int,default=-1)
    ap.add_argument('--input',default='scaled_offsets_full')
    args=ap.parse_args();assert args.tag.replace('_','').isalnum()
    assert args.input.replace('_','').isalnum()
    start=time.time();source=HERE/'runs'/(args.input+'.json.gz')
    d=json.loads(gzip.decompress(source.read_bytes()));old=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex)
    names=['A','B','r','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    A,B,r,z=c.gens();zero,one=c.constant(0),c.constant(1)
    units=[r,z,r+8,r+16,r-2,r-8]
    monomials=[(2,0,0),(1,1,0),(1,0,1),(0,2,0),(0,1,1),(0,0,2),(1,0,0),(0,1,0),(0,0,1)]
    def normalize(R):
        if not any(R):return one,R
        common=None
        for p in R:
            if p:common=p if common is None else common.gcd(p)
        factor=one
        for u in units:
            while True:
                q,rem=divmod(common,u)
                if rem:break
                factor*=u;common=q
        R=[p/factor for p in R]
        q=next(p.leading_coefficient() for p in R if p)
        return factor*q,[p/q for p in R]
    rows=[];initial=[];seen=set()
    for row in d['rows']:
        if row['constant_terms'] or row['offset_degree']>2:continue
        f=parse(row['polynomial'],old,d['names']);groups=[{} for _ in monomials]
        for mon,co in f.to_dict().items():groups[monomials.index(mon[:3])][mon[3:]]=co
        R=[c.from_dict(t) for t in groups]
        key=tuple(map(str,R))
        if key in seen:continue
        seen.add(key);label='row_'+str(row['index']);rows.append((label,R))
        initial.append({'id':label,'source_index':row['index'],'labels':row['labels'],'coefficients':list(map(str,R))})
        if row['offset_degree']==1 and not args.no_products:
            for j in range(3):
                T=[zero]*9
                for k in range(3):
                    ex=[0,0,0];ex[j]+=1;ex[k]+=1;T[monomials.index(tuple(ex))]=R[6+k]
                newlabel=label+'_times_'+str(j);rows.append((newlabel,T))
                initial.append({'id':newlabel,'parent':label,'multiplied_offset_index':j,'coefficients':list(map(str,T))})
    steps=[];pivots=[];linear=[];remaining=set(range(6));status='complete'
    while remaining:
        keep=[]
        for label,R in rows:
            if any(R[:6]):keep.append((label,R))
            elif any(R):
                linear.append({'id':label,'coefficients':list(map(str,R[6:]))})
                print('LINEAR',label,'terms',[len(p) for p in R[6:]],flush=True)
        rows=keep
        eligible=[(sum(len(p) for p in R),len(R[col]),col,i) for i,(lab,R) in enumerate(rows) for col in remaining if R[col]]
        if not eligible:break
        if not pivots and args.first_column>=0:
            preferred=[v for v in eligible if v[2]==args.first_column]
            if preferred:eligible=preferred
        _,_,col,i=min(eligible);plab,P=rows.pop(i);remaining.remove(col)
        pivots.append({'id':plab,'column':col,'coefficients':list(map(str,P))})
        print('PIVOT',plab,'column',col,'terms',[len(p) for p in P],flush=True)
        after=[]
        for label,R in rows:
            if not R[col]:after.append((label,R));continue
            gcd=P[col].gcd(R[col]);m=P[col]/gcd;n=R[col]/gcd
            raw=[m*x-n*y for x,y in zip(R,P)];unit,T=normalize(raw)
            assert all(m*x-n*y==unit*t for x,y,t in zip(R,P,T))
            steps.append({'row':label,'pivot':plab,'column':col,'multipliers':[str(m),str(n)],
                          'removed_parameter_unit':str(unit),'row_after':list(map(str,T))})
            if any(T):after.append((label,T))
            total=sum(len(p) for p in T)
            print('STEP',label,'terms',total,'unit_terms',len(unit),'seconds',round(time.time()-start,3),flush=True)
            if total>25000 or resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000 or time.time()-start>50:
                status='light scheduling bound; preserved exact partial trace, no exclusion inference';break
        rows=after
        if status!='complete':break
    for label,R in rows:
        if not any(R[:6]) and any(R):linear.append({'id':label,'coefficients':list(map(str,R[6:]))})
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
         'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'names':names,'monomials':monomials,
         'initial':initial,'steps':steps,'pivots':pivots,'linear_consequences':linear,'status':status,
         'guard':d['guard'],'scope':'Every displayed linear consequence is necessary on the original parameter guard; C and all background factors remain uninverted.'}
    payload=gzip.compress((json.dumps(out,separators=(',',':'),default=int)+'\n').encode(),mtime=0)
    if len(payload)<2000000:
        (HERE/'runs'/(args.tag+'.json.gz')).write_bytes(payload)
    else:
        parts=[]
        for i in range(0,len(payload),1500000):
            dest=HERE/'runs'/(args.tag+'.json.gz.part'+str(i//1500000))
            piece=payload[i:i+1500000];dest.write_bytes(piece)
            parts.append({'name':dest.name,'sha256':hashlib.sha256(piece).hexdigest(),'bytes':len(piece)})
        manifest={'updated':out['updated'],'parts':parts,'assembled_sha256':hashlib.sha256(payload).hexdigest(),
                  'format':'Concatenate binary parts in listed order, verify assembled SHA256, then gzip-decompress and JSON-decode.'}
        (HERE/'runs'/(args.tag+'.manifest.json')).write_text(json.dumps(manifest,separators=(',',':'))+'\n')
    print('DONE',status,'linears',len(linear),'pivots',len(pivots),'bytes',len(payload),
          'seconds',round(time.time()-start,3),'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
