# Last updated 2026-11-22 20:29 by X41 (Codex), structural assistant
"""Polynomial offset-module consequences on ORIGINAL guard lines; z-unit normalization only."""
import argparse,gzip,json,time,subprocess,resource,itertools,hashlib
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
def monomials(n,d):
    return sorted((e for e in itertools.product(range(d+1),repeat=n) if 0<sum(e)<=d),key=lambda e:(-sum(e),tuple(-q for q in e)))
def run(line,degree,products):
    start=time.time();source=H/'runs'/('guard_offsets_'+line+'.json.gz');d=json.loads(gzip.decompress(source.read_bytes()))
    n=len(d['normal_names']);old=fmpq_mpoly_ctx.get(d['names'],ordering=Ordering.lex)
    names=['A','B','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,z=c.gens();zero=c.constant(0);one=c.constant(1)
    mons=monomials(n,degree);index={m:i for i,m in enumerate(mons)};nonlinear=sum(sum(m)>1 for m in mons)
    rows=[];initial=[];seen=set()
    for rr in d['rows']:
        if rr['constant_terms'] or rr['offset_degree']<1 or rr['offset_degree']>degree:continue
        f=parse(rr['polynomial'],old,d['names']);mult=[(0,)*n]
        if products:mult+=monomials(n,degree-rr['offset_degree'])
        for ex in mult:
            groups=[{} for _ in mons]
            for m,co in f.to_dict().items():
                target=tuple(a+b for a,b in zip(ex,m[:n]));groups[index[target]][m[n:]]=co
            R=[c.from_dict(g) for g in groups];key=tuple(map(str,R))
            if key in seen:continue
            seen.add(key);label='row'+str(rr['index'])+('_m'+''.join(map(str,ex)) if any(ex) else '')
            rows.append((label,R));initial.append({'id':label,'source_index':rr['index'],'offset_multiplier':ex,'coefficients':list(map(str,R))})
    def normalize(R):
        if not any(R):return one,R
        k=min(m[2] for p in R if p for m in p.to_dict());unit=z**k
        coeff=next(p.leading_coefficient() for p in R if p);unit*=coeff
        return unit,[p/unit for p in R]
    steps=[];pivots=[];linears=[];remaining=set(range(nonlinear));status='complete'
    while remaining:
        keep=[]
        for label,R in rows:
            if any(R[:nonlinear]):keep.append((label,R))
            elif any(R):
                linears.append({'id':label,'coefficients':list(map(str,R[nonlinear:]))})
                print('LINEAR',line,label,'terms',[len(p) for p in R[nonlinear:]],flush=True)
        rows=keep
        eligible=[(sum(len(p) for p in R),len(R[col]),col,i) for i,(lab,R) in enumerate(rows) for col in remaining if R[col]]
        if not eligible:break
        _,_,col,i=min(eligible);lab,P=rows.pop(i);remaining.remove(col)
        pivots.append({'id':lab,'column':col,'coefficients':list(map(str,P))})
        print('PIVOT',line,lab,'column',col,'terms',sum(len(p) for p in P),flush=True)
        after=[]
        for label,R in rows:
            if not R[col]:after.append((label,R));continue
            g=P[col].gcd(R[col]);m=P[col]/g;q=R[col]/g;raw=[m*r-q*p for r,p in zip(R,P)];unit,T=normalize(raw)
            assert all(m*r-q*p==unit*t for r,p,t in zip(R,P,T))
            steps.append({'row':label,'pivot':lab,'column':col,'multipliers':[str(m),str(q)],'removed_z_unit':str(unit),'row_after':list(map(str,T))})
            if any(T):after.append((label,T))
            if sum(len(p) for p in T)>25000 or resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000 or time.time()-start>50:
                status='Light-work scheduling bound; partial necessary consequences only';break
        rows=after
        if status!='complete':break
    for label,R in rows:
        if not any(R[:nonlinear]) and any(R):linears.append({'id':label,'coefficients':list(map(str,R[nonlinear:]))})
    output={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
            'line':line,'names':names,'offset_names':d['names'][:n],'monomials':mons,'degree':degree,'products':products,
            'initial':initial,'steps':steps,'pivots':pivots,'linear_consequences':linears,'status':status,'guard':'z!=0 only',
            'scope':'Every stored linear consequence follows on the whole ORIGINAL guard line; no background polynomial is inverted.'}
    raw=(json.dumps(output,separators=(',',':'),default=int)+'\n').encode();payload=gzip.compress(raw,mtime=0)
    tag='guard_module_'+line+'_d'+str(degree)+('_prod' if products else '')
    if len(payload)>=1900000:
        pieces=[]
        for j,k in enumerate(range(0,len(raw),1600000)):
            name=tag+'_part'+str(j).zfill(3)+'.txt.gz';packed=gzip.compress(raw[k:k+1600000],mtime=0)
            assert len(packed)<1900000;(H/'runs'/name).write_bytes(packed);pieces.append({'file':name,'sha256':hashlib.sha256(packed).hexdigest()})
        payload=gzip.compress(json.dumps({'serialized_json_parts':pieces,'serialized_sha256':hashlib.sha256(raw).hexdigest()}).encode(),mtime=0)
    (H/'runs'/(tag+'.json.gz')).write_bytes(payload)
    print('DONE',line,'degree',degree,'products',products,'linears',len(linears),'pivots',len(pivots),'status',status,
          'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--line',choices=['all','g_m16','g_m8','g_2','g_8'],default='all')
    ap.add_argument('--degree',type=int,choices=[2,3],default=2);ap.add_argument('--products',action='store_true');args=ap.parse_args()
    for line in ['g_m16','g_m8','g_2','g_8'] if args.line=='all' else [args.line]:run(line,args.degree,args.products)
