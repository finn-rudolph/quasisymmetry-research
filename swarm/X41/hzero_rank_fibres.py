# Last updated 2026-11-22 20:19 by X41 (Codex), structural assistant
"""Exact finite-algebra triangularization of full h=0 offset exceptions; no GB."""
import argparse,gzip,json,time,subprocess,resource,hashlib
from pathlib import Path
from flint import fmpq_poly,nmod_poly,fmpq_mpoly_ctx,Ordering
from fractions import Fraction
from affine_reduce import parse
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--branch',type=int,choices=[22,47],required=True)
ap.add_argument('--monic',action='store_true',help='Normalize each Euclidean remainder to control rational height')
ap.add_argument('--prime',type=int,default=0,help='Diagnostic modular replay only; not a characteristic-zero conclusion')
args=ap.parse_args()
d=json.loads(gzip.decompress((H/'runs/hzero_rank_container.json.gz').read_bytes()))
e=json.loads(gzip.decompress((H/'runs/hzero_rank_elim.json.gz').read_bytes()))
r=json.loads(gzip.decompress((H/'runs/hzero_rank_refine.json.gz').read_bytes()))
l=json.loads(gzip.decompress((H/'runs/hzero_rank_locus.json.gz').read_bytes()))
names=d['names'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);start=time.time()
denominator_count=0
def scalar(q):
    global denominator_count
    if not args.prime:return q
    a=Fraction(str(q));assert a.denominator%args.prime,'Nonunit input denominator'
    denominator_count+=1
    return a.numerator%args.prime*pow(a.denominator%args.prime,-1,args.prime)%args.prime
def poly(values):
    return nmod_poly([scalar(q) for q in values],args.prime) if args.prime else fmpq_poly(values)
zero=poly([]);one=poly([1]);z=poly([0,1]);inv_cache={};inverses=[];traces=[]
def univ(f):
    assert f.degrees()[1:]==(0,0)
    out=[0]*(f.degrees()[0]+1)
    for mon,co in f.to_dict().items():out[mon[0]]=co
    return poly(out)
W=univ(parse(r['branches'][0 if args.branch==22 else 2]['gcd'],ctx,names));assert W.degree()==args.branch
def red(a):return a%W
def serial(a):return [str(t) for t in a.coeffs()]
def pserial(a):return [serial(t) for t in a]
def monitor(label):
    rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(label,'seconds',round(time.time()-start,3),'rss',rss,flush=True)
    if rss>200000:raise RuntimeError('Light RSS bound; no conclusion from stop')
def inv(a):
    a=red(a);assert a
    key=tuple(serial(a))
    if key in inv_cache:return inv_cache[key]
    g,s,t=a.xgcd(W)
    if g!=1:
        raise RuntimeError('NONUNIT coefficient: parameter split required; gcd degree '+str(g.degree()))
    assert s*a+t*W==1
    quotient,out=divmod(s,W);t+=quotient*a
    assert a*out+t*W==1 and red(a*out)==1
    inv_cache[key]=out;inverses.append({'element':serial(a),'inverse':serial(out),'bezout_W':serial(t)})
    return out
def trim(a):
    while a and not a[-1]:a.pop()
    return a
def plus(a,b):return trim([red((a[i] if i<len(a) else zero)+(b[i] if i<len(b) else zero)) for i in range(max(len(a),len(b)))])
def neg(a):return [-p for p in a]
def times(a,b):
    if not a or not b:return []
    out=[zero]*(len(a)+len(b)-1)
    for i,p in enumerate(a):
        for j,q in enumerate(b):out[i+j]+=p*q
    return trim([red(p) for p in out])
def scale(a,q):return trim([red(p*q) for p in a])
def divide(a,b):
    a=list(a);out=[];ib=inv(b[-1])
    while a and len(a)>=len(b):
        k=len(a)-len(b);t=red(a[-1]*ib);term=[zero]*k+[t]
        out=plus(out,term);a=plus(a,neg(times(term,b)))
    return trim(out),trim(a)
def gcd(a,b,label):
    initial=[pserial(a),pserial(b)];qs=[];normalizations=[];aa,bb=a,b
    while b:
        q,rem=divide(a,b);assert plus(times(q,b),rem)==a
        scalar=inv(rem[-1]) if rem and args.monic else one
        normalizations.append(serial(scalar));qs.append(pserial(q))
        a,b=b,scale(rem,scalar);monitor(label+' Euclid '+str(len(a)-1)+','+str(len(b)-1))
    scalar=inv(a[-1]);ans=scale(a,scalar)
    traces.append({'label':label,'initial':initial,'quotients':qs,'remainder_scales':normalizations,
                   'final_scale':serial(scalar),'gcd':pserial(ans)})
    return ans
def coeff_A(f):
    dd={}
    for m,co in f.to_dict().items():
        assert m[2]==0
        a=dd.setdefault(m[1],{})
        a[m[0]]=co
    out=[]
    for k in range(max(dd,default=-1)+1):
        cs=dd.get(k,{});arr=[0]*(max(cs,default=-1)+1)
        for j,v in cs.items():arr[j]=v
        out.append(red(poly(arr)))
    return trim(out)
def powers(a,n):
    out=[one]
    for _ in range(n):out.append(red(out[-1]*a))
    return out
def eval_A(f,a0):
    aa=powers(a0,max(f.degrees()[1],0));dd={}
    for m,co in f.to_dict().items():dd[m[2]]=dd.get(m[2],zero)+scalar(co)*red(z**m[0]*aa[m[1]])
    return trim([red(dd.get(k,zero)) for k in range(max(dd,default=-1)+1)])
def eval_poly(pp,b0):
    out=zero
    for p in reversed(pp):out=red(out*b0+p)
    return out
record={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),
        'branch':args.branch,'prime':args.prime,'W_coefficients_low_first':serial(W),'guard':'g!=0, z=g^-2; all inverses carry Bezout certificates',
        'scope':('MODULAR DIAGNOSTIC ONLY; no characteristic-zero conclusion.' if args.prime else 'Exact finite-algebra Euclidean replay; no irreducibility assumption on W.')}
tag='hzero_rank_fibre'+str(args.branch)+('_monic' if args.monic else '')+('_p'+str(args.prime) if args.prime else '')
def save(status):
    record.update({'status':('MODULAR ONLY: ' if args.prime else '')+status,'coefficient_inverses':inverses,
                   'euclidean_traces':traces,'checked_input_denominators':denominator_count})
    raw=(json.dumps(record,separators=(',',':'),default=int)+'\n').encode();payload=gzip.compress(raw,mtime=0)
    if len(payload)>=1900000:
        parts=[]
        for i,begin in enumerate(range(0,len(raw),1600000)):
            name=tag+'_part'+str(i).zfill(3)+'.txt.gz';packed=gzip.compress(raw[begin:begin+1600000],mtime=0)
            assert len(packed)<1900000;(H/'runs'/name).write_bytes(packed)
            parts.append({'file':name,'sha256':hashlib.sha256(packed).hexdigest()})
        payload=gzip.compress(json.dumps({'serialized_json_parts':parts,'serialized_sha256':hashlib.sha256(raw).hexdigest()}).encode(),mtime=0)
    (H/'runs'/(tag+'.json.gz')).write_bytes(payload);monitor('SAVED '+status)
try:
    pair=['Q','P'] if args.branch==22 else ['P','R']
    pp=[coeff_A(parse(d['factors'][k],ctx,names)) for k in pair]
    common=gcd(pp[0],pp[1],'A');record['A_pair']=pair;record['A_gcd']=pserial(common)
    if len(common)!=2:
        save('A gcd degree '+str(len(common)-1)+' requires further treatment');raise SystemExit()
    a0=-common[0];record['A0']=serial(a0);save('A coordinate certified')
    mpolys=[parse(s,ctx,names) for s in e['minors_primitive']]
    bp=[eval_A(f,a0) for f in mpolys];record['B_minor_polynomials']=[pserial(p) for p in bp]
    bg=[]
    for i,p in enumerate(bp):
        if not p:continue
        bg=scale(p,inv(p[-1])) if not bg else gcd(bg,p,'B minor '+str(i))
        if len(bg)==1:break
    record['B_gcd']=pserial(bg)
    if len(bg)==1:save('EMPTY: joint minors already unit');raise SystemExit()
    if len(bg)!=2:save('B gcd degree '+str(len(bg)-1)+' requires further treatment');raise SystemExit()
    b0=-bg[0];record['B0']=serial(b0);save('A and B coordinates certified')
    matrix=[[eval_poly(eval_A(parse(s,ctx,names),a0),b0) for s in row['coefficients']] for row in l['rows']]
    record['linear_matrix']=[[serial(a) for a in row] for row in matrix]
    selected=next(((i,j) for i,row in enumerate(matrix) for j,a in enumerate(row) if a),None)
    if selected is None:save('Rank-zero matrix: two offset variables remain');raise SystemExit()
    i,j=selected;row=matrix[i]
    direction=[-red(row[1]*inv(row[0])),one] if j==0 else [one,-red(row[0]*inv(row[1]))]
    assert all(red(row[0]*direction[0]+row[1]*direction[1])==0 for row in matrix)
    record['offset_direction']=[serial(a) for a in direction];record['direction_pivot']=[i,j]
    src=json.loads(gzip.decompress((H/'runs/hzero_offsets.json.gz').read_bytes()))
    oldnames=src['names'];old=fmpq_mpoly_ctx.get(oldnames,ordering=Ordering.lex)
    original=[];dg=[]
    for rr in src['rows']:
        f=parse(rr['polynomial'],old,oldnames)
        weight=max(m[0]+2*m[1]+2*m[2]+3*m[3]+5*m[4] for m in f.to_dict())
        aa=powers(a0,max(f.degrees()[3],0));bb=powers(b0,max(f.degrees()[4],0))
        uu=powers(direction[0],max(f.degrees()[1],0));vv=powers(direction[1],max(f.degrees()[2],0));dd={}
        for m,co in f.to_dict().items():
            diff=weight-m[0]-2*m[1]-2*m[2]-3*m[3]-5*m[4];assert diff>=0 and diff%2==0
            val=red(z**(diff//2)*aa[m[3]]);val=red(val*bb[m[4]]);val=red(val*uu[m[1]]);val=red(val*vv[m[2]])
            dd[m[1]+m[2]]=dd.get(m[1]+m[2],zero)+scalar(co)*val
        p=trim([red(dd.get(k,zero)) for k in range(max(dd,default=-1)+1)])
        original.append({'index':rr['index'],'weight':weight,'coefficients':pserial(p)})
        monitor('ORIGINAL ROW '+str(rr['index'])+' delta degree '+str(len(p)-1))
        if not p:continue
        dg=scale(p,inv(p[-1])) if not dg else gcd(dg,p,'delta row '+str(rr['index']))
        if len(dg)==1:break
    record['original_rows_used']=original;record['delta_gcd']=pserial(dg)
    save('EMPTY: original normalized offset equations have unit gcd' if len(dg)==1 else 'Original delta gcd degree '+str(len(dg)-1))
except Exception as exc:
    record['error']=str(exc);save('UNRESOLVED: '+str(exc));raise
