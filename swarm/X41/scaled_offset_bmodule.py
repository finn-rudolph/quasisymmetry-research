# Last updated 2026-11-22 20:39 by X41 (Codex), moving-family assistant
"""Eliminate B powers from the exact linear offset equations without guards on A."""
import argparse,gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prolong',action='store_true');ap.add_argument('--tag',default='scaled_offset_bmodule')
    ap.add_argument('--prolong-degree',type=int,choices=[1,2],default=1)
    args=ap.parse_args();assert args.tag.replace('_','').isalnum()
    start=time.time();source=HERE/'runs/scaled_offset_module_cubic.json.gz'
    d=json.loads(gzip.decompress(source.read_bytes()));old=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex)
    names=['A','r','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,r,z=c.gens();zero,one=c.constant(0),c.constant(1)
    units=[r,z,r+8,r+16,r-2,r-8];rows=[];initial=[]
    for record in d['linear_consequences']:
        groups=[{} for _ in range(9)]
        for j,text in enumerate(record['coefficients']):
            for m,co in parse(text,old,d['names']).to_dict().items():
                ia,ib,ir,iz=m;assert ib<=2
                groups[3*(2-int(ib))+j][(ia,ir,iz)]=co
        R=[c.from_dict(g) for g in groups];rows.append((record['id'],R))
        initial.append({'id':record['id'],'coefficients':list(map(str,R))})
    if args.prolong:
        previous_path=HERE/'runs/scaled_offset_bmodule.json.gz';previous=json.loads(gzip.decompress(previous_path.read_bytes()))
        for record in previous['B_free_linear_rows']:
            if record['id']=='row_34':continue
            R=[parse(s,c,names) for s in record['coefficients']]
            for power in range(args.prolong_degree+1):
                T=[zero]*9
                for j,p in enumerate(R):T[3*(2-power)+j]=p
                label=record['id']+'_prolong_B'+str(power);rows.append((label,T))
                initial.append({'id':label,'coefficients':list(map(str,T)),
                                'source_B_free_row':record['id'],'B_power':power,
                                'source_sha256':hashlib.sha256(previous_path.read_bytes()).hexdigest()})
    def normalize(R):
        common=None
        for p in R:
            if p:common=p if common is None else common.gcd(p)
        if common is None:return one,R
        unit=one
        for q in units:
            while True:
                quotient,remainder=divmod(common,q)
                if remainder:break
                unit*=q;common=quotient
        R=[p/unit for p in R];lc=next(p.leading_coefficient() for p in R if p)
        return unit*lc,[p/lc for p in R]
    steps=[];pivots=[];linear=[];remaining=set(range(6));status='complete'
    while remaining:
        keep=[]
        for label,R in rows:
            if any(R[:6]):keep.append((label,R))
            elif any(R):
                linear.append({'id':label,'coefficients':list(map(str,R[6:]))})
                print('B_FREE',label,'terms',[len(p) for p in R[6:]],flush=True)
        rows=keep
        eligible=[(sum(len(p) for p in R),len(R[col]),col,i) for i,(label,R) in enumerate(rows) for col in remaining if R[col]]
        if not eligible:break
        degree=min(v[2]//3 for v in eligible);eligible=[v for v in eligible if v[2]//3==degree]
        _,_,col,i=min(eligible);plab,P=rows.pop(i);remaining.remove(col)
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
            if sum(map(len,T))>25000 or resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000 or time.time()-start>50:
                status='light scheduling bound; partial exact trace only';break
        rows=after
        if status!='complete':break
    for label,R in rows:
        if not any(R[:6]) and any(R):linear.append({'id':label,'coefficients':list(map(str,R[6:]))})
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
         'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'names':names,
         'columns':['B²U','B²V','B²W','BU','BV','BW','U','V','W'],'initial':initial,'steps':steps,'pivots':pivots,
         'B_free_linear_rows':linear,'status':status,'scope':'Exact necessary B-independent linear offset equations; no A/background factor divided.'}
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
