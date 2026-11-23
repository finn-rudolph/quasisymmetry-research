# Last updated 2026-11-22 22:04 by X41 (Codex), moving-family assistant
"""Exact B-module closure on explicitly retained T/A18/H/r-3 complement charts."""
import argparse,gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prolong',action='store_true');ap.add_argument('--tag',default='scaled_offset_bmodule_local')
    ap.add_argument('--prolong-degree',type=int,choices=[1,2,3,4],default=1)
    ap.add_argument('--source-prolong',action='store_true',help='Include all original-row B multiples through the selected B degree')
    ap.add_argument('--pivot-plan',help='JSON list of source row labels and columns; changes choices only, never allowed units')
    args=ap.parse_args();assert args.tag.replace('_','').isalnum()
    start=time.time();source=HERE/'runs/scaled_offset_module_cubic.json.gz'
    d=json.loads(gzip.decompress(source.read_bytes()));old=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex)
    names=['A','r','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,r,z=c.gens();zero,one=c.constant(0),c.constant(1)
    units=[r,z,r+8,r+16,r-2,r-8];rows=[];initial=[]
    maximum_B=max(2,args.prolong_degree);nonconstant_columns=3*maximum_B;width=nonconstant_columns+3
    supportpath=HERE/'runs/scaled_offset_bmodule_support.json.gz';support=json.loads(gzip.decompress(supportpath.read_bytes()))
    A18=next(parse(s,c,names) for s,e in support['gcd_factorization']['factors'] if len(parse(s,c,names))==18)
    T=(32*r-48*z+96)*A-497*r**3-30*r**2*z+2076*r**2+27*r*z**2+112*r*z-1656*r-60*z**2-16*z+224
    additional=[T,A18,7*r+z-24,r-3];units+=additional
    def strip_common(R):
        common=next((p for p in R if p),None)
        if common is None:return one,R
        for p in R:
            if p:common=common.gcd(p)
        unit=one
        for q in units:
            while True:
                quotient,remainder=divmod(common,q)
                if remainder:break
                unit*=q;common=quotient
        S=[p/unit for p in R];lc=next(p.leading_coefficient() for p in S if p)
        return unit*lc,[p/lc for p in S]
    for record in d['linear_consequences']:
        groups=[{} for _ in range(width)]
        for j,text in enumerate(record['coefficients']):
            for m,co in parse(text,old,d['names']).to_dict().items():
                ia,ib,ir,iz=m;assert ib<=2
                groups[3*(maximum_B-int(ib))+j][(ia,ir,iz)]=co
        R=[c.from_dict(g) for g in groups]
        actual_degree=max(maximum_B-i//3 for i,p in enumerate(R) if p)
        for shift in range(maximum_B-actual_degree+1 if args.source_prolong else 1):
            shifted=R[3*shift:]+[zero]*(3*shift);label=record['id']+('_source_B'+str(shift) if shift else '')
            rows.append((label,shifted));initial.append({'id':label,'coefficients':list(map(str,shifted)),
                'source_linear_row':record['id'],'source_B_power':shift})
    if args.prolong:
        previous_path=HERE/'runs/scaled_offset_bmodule.json.gz';previous=json.loads(gzip.decompress(previous_path.read_bytes()))
        for record in previous['B_free_linear_rows']:
            if record['id']=='row_34':continue
            rawR=[parse(s,c,names) for s in record['coefficients']];initial_unit,R=strip_common(rawR)
            for power in range(args.prolong_degree+1):
                T=[zero]*width
                for j,p in enumerate(R):T[3*(maximum_B-power)+j]=p
                label=record['id']+'_prolong_B'+str(power);rows.append((label,T))
                initial.append({'id':label,'coefficients':list(map(str,T)),
                                'source_B_free_row':record['id'],'B_power':power,
                                'initial_removed_chart_unit':str(initial_unit),
                                'source_sha256':hashlib.sha256(previous_path.read_bytes()).hexdigest()})
    def normalize(R):
        return strip_common(R)
    pivot_plan=json.loads(Path(args.pivot_plan).read_text())['pivots'] if args.pivot_plan else None
    steps=[];pivots=[];linear=[];remaining=set(range(nonconstant_columns));status='complete'
    while remaining:
        keep=[]
        for label,R in rows:
            if any(R[:nonconstant_columns]):keep.append((label,R))
            elif any(R):
                linear.append({'id':label,'coefficients':list(map(str,R[nonconstant_columns:]))})
                print('B_FREE',label,'terms',[len(p) for p in R[nonconstant_columns:]],flush=True)
        rows=keep
        eligible=[(sum(len(p) for p in R),len(R[col]),col,i) for i,(label,R) in enumerate(rows) for col in remaining if R[col]]
        if not eligible:break
        if pivot_plan is None:
            degree=min(v[2]//3 for v in eligible);eligible=[v for v in eligible if v[2]//3==degree]
            _,_,col,i=min(eligible)
        else:
            desired=pivot_plan[len(pivots)];matches=[entry for entry in eligible if entry[2]==desired['column'] and rows[entry[3]][0]==desired['row']]
            assert len(matches)==1,(desired,matches);_,_,col,i=matches[0]
        plab,P=rows.pop(i);remaining.remove(col)
        pivots.append({'id':plab,'column':col,'coefficients':list(map(str,P))})
        print('PIVOT',plab,'col',col,'terms',[len(p) for p in P],flush=True)
        after=[]
        for label,R in rows:
            if not R[col]:after.append((label,R));continue
            gcd=P[col].gcd(R[col]);m=P[col]/gcd;n=R[col]/gcd
            raw=[m*x-n*y for x,y in zip(R,P)];unit,T=normalize(raw)
            assert all(m*x-n*y==unit*t for x,y,t in zip(R,P,T))
            steps.append({'row':label,'pivot':plab,'column':col,'multipliers':[str(m),str(n)],
                          'removed_parameter_unit':str(unit),'row_after':list(map(str,T))})
            if any(T):after.append((label,T))
            print('STEP',label,'terms',sum(map(len,T)),'seconds',round(time.time()-start,3),flush=True)
            if sum(map(len,T))>40000 or resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:
                status='light scheduling bound; partial exact trace only';break
        rows=after
        if status!='complete':break
    for label,R in rows:
        if not any(R[:nonconstant_columns]) and any(R):linear.append({'id':label,'coefficients':list(map(str,R[nonconstant_columns:]))})
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
         'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'names':names,
         'columns':[('B^'+str(power)+'*' if power else '')+label for power in range(maximum_B,-1,-1) for label in ['U','V','W']],'initial':initial,'steps':steps,'pivots':pivots,
         'B_free_linear_rows':linear,'status':status,'scope':'Exact necessary B-independent linear offset equations; no A/background factor divided.'}
    out.update({'additional_localization_guards':list(map(str,additional)),
       'support_sha256':hashlib.sha256(supportpath.read_bytes()).hexdigest(),
       'scope':'Exact necessary localized module consequences only where T*A18*(7r+z-24)*(r-3) and originalparameterguard are nonzero. Every removed content is recorded; resource stops are scheduling only.'})
    if args.pivot_plan:out['pivot_plan_source_sha256']=hashlib.sha256(Path(args.pivot_plan).read_bytes()).hexdigest()
    payload=gzip.compress((json.dumps(out,separators=(',',':'),default=int)+'\n').encode(),mtime=0)
    if len(payload)<2000000:(HERE/'runs'/(args.tag+'.json.gz')).write_bytes(payload)
    else:
        parts=[]
        for i in range(0,len(payload),1500000):
            dest=HERE/'runs'/(args.tag+'.json.gz.part'+str(i//1500000));piece=payload[i:i+1500000];dest.write_bytes(piece)
            parts.append({'name':dest.name,'sha256':hashlib.sha256(piece).hexdigest(),'bytes':len(piece)})
        manifest={'updated':out['updated'],'parts':parts,'assembled_sha256':hashlib.sha256(payload).hexdigest(),
                  'format':'Concatenate parts, verify hash, gzip-decompress, JSON-decode.'}
        (HERE/'runs'/(args.tag+'.manifest.json')).write_text(json.dumps(manifest,separators=(',',':'))+'\n')
    print('DONE',status,'linear_rows',len(linear),'pivots',len(pivots),'bytes',len(payload),
          'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
