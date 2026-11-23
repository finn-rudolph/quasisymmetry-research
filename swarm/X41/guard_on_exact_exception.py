# Last updated 2026-11-22 21:56 by X41 (Codex), structural assistant
"""Exact rational finite-algebra replay on the surviving projective degree-drop factor."""
import argparse,json,gzip,time,subprocess,resource,itertools,hashlib
from pathlib import Path
from flint import fmpq,fmpq_poly,fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--line',required=True);ap.add_argument('--degree',type=int,default=38);args=ap.parse_args();line=args.line;start=time.time()
def load(s):
    d=json.loads(gzip.decompress((H/'runs'/s).read_bytes()))
    if 'serialized_json_parts' not in d:return d
    raw=b''.join(gzip.decompress((H/'runs'/q['file']).read_bytes()) for q in d['serialized_json_parts'])
    assert hashlib.sha256(raw).hexdigest()==d['serialized_sha256'];return json.loads(raw)
factor=load('guard_on_factor_'+line+'.json.gz');row=next(r for r in factor['factors'] if r['degree']==args.degree)
W=fmpq_poly([fmpq(q) for q in row['coefficients']]);W/=W[W.degree()];assert W.gcd(W.derivative())==1
core=load('guard_explicit_'+line+'_core.json.gz')
hint_path='guard_on_finite_'+line+'_p65521_only'+str(args.degree)+'.json.gz'
if not (H/'runs'/hint_path).exists():hint_path='guard_on_finite_'+line+'_p65521.json.gz'
probe=load(hint_path)
def nodes(x):
    if isinstance(x,dict):
        yield x
        for q in x.values():yield from nodes(q)
    elif isinstance(x,list):
        for q in x:yield from nodes(q)
hint=next(n for n in nodes(probe) if n.get('status')=='OPEN projective infinity degeneracy' and len(n['W'])-1==args.degree)
c=fmpq_mpoly_ctx.get(core['names'],ordering=Ordering.lex);B,z=c.gens();zero=fmpq_poly([]);one=fmpq_poly([1]);zz=fmpq_poly([0,1]);units=[];traces=[];cache={}
def red(a):return a%W
def ser(a):return [str(q) for q in a.coeffs()]
def ps(a):return [ser(q) for q in a]
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'line':line,'degree':args.degree,
     'W':ser(W),'hint_file':hint_path,'units':units,'euclidean_traces':traces,'scope':'Exact rational finite-algebra identities, with no irreducibility assumption on W.'}
def save(status):
    out['status']=status;raw=(json.dumps(out,separators=(',',':'),default=int)+'\n').encode();payload=gzip.compress(raw,mtime=0);tag='guard_on_exact_'+line+'_d'+str(args.degree)
    if len(payload)>=1900000:
        parts=[]
        for i,k in enumerate(range(0,len(raw),1600000)):
            name=tag+'_part'+str(i).zfill(3)+'.txt.gz';block=gzip.compress(raw[k:k+1600000],mtime=0)
            assert len(block)<1900000;(H/'runs'/name).write_bytes(block);parts.append({'file':name,'sha256':hashlib.sha256(block).hexdigest()})
        payload=gzip.compress(json.dumps({'serialized_json_parts':parts,'serialized_sha256':hashlib.sha256(raw).hexdigest()}).encode(),mtime=0)
    (H/'runs'/(tag+'.json.gz')).write_bytes(payload)
def report(s):
    rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss;print(s,'seconds',round(time.time()-start,3),'rss',rss,flush=True)
    if rss>200000:raise RuntimeError('Light RSS boundary; exact partial identities retained')
def inv(a):
    a=red(a);key=tuple(ser(a))
    if key in cache:return cache[key]
    g,s,t=a.xgcd(W)
    if g!=1:raise RuntimeError('Nonunit rational coefficient; exact parameter split required degree '+str(g.degree()))
    assert s*a+t*W==1;q,s=divmod(s,W);t+=q*a;assert s*a+t*W==1
    units.append({'element':ser(a),'inverse':ser(s),'bezout_W':ser(t)});cache[key]=s;return s
def trim(a):
    while a and not a[-1]:a.pop()
    return a
def add(a,b):return trim([red((a[i] if i<len(a) else zero)+(b[i] if i<len(b) else zero)) for i in range(max(len(a),len(b)))])
def mul(a,b):
    if not a or not b:return []
    out=[zero]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return trim([red(q) for q in out])
def scale(a,s):return trim([red(q*s) for q in a])
def divide(a,b):
    a=list(a);q=[];ib=inv(b[-1])
    while a and len(a)>=len(b):
        term=[zero]*(len(a)-len(b))+[red(a[-1]*ib)];q=add(q,term);a=add(a,[-v for v in mul(term,b)])
    return q,a
def gcd(a,b,label):
    init=[ps(a),ps(b)];qs=[];ss=[]
    while b:
        q,r=divide(a,b);assert add(mul(q,b),r)==a;s=inv(r[-1]) if r else one
        qs.append(ps(q));ss.append(ser(s));a,b=b,scale(r,s);report(label+' Euclid '+str(len(a)-1)+','+str(len(b)-1))
    s=inv(a[-1]);g=scale(a,s);traces.append({'label':label,'initial':init,'quotients':qs,'remainder_scales':ss,'final_scale':ser(s),'gcd':ps(g)});return g
def coeffB(f):
    dd={}
    for m,co in f.to_dict().items():dd.setdefault(m[0],{})[m[1]]=co
    out=[]
    for k in range(max(dd,default=-1)+1):
        d=dd.get(k,{});arr=[0]*(max(d,default=-1)+1)
        for j,co in d.items():arr[j]=co
        out.append(red(fmpq_poly(arr)))
    return trim(out)
def evalB(q,b0):
    ans=zero
    for co in reversed(q):ans=red(ans*b0+co)
    return ans
try:
    P=parse(core['B_cover']['polynomial'],c,core['names']);HR=parse(probe['universal_compatibility'],c,core['names'])
    norm=coeffB(parse(core['B_cover']['normalizing_factor'],c,core['names']));assert len(norm)==1;inv(norm[0])
    bg=gcd(coeffB(P),coeffB(HR),'B');out['B_gcd']=ps(bg);save('PARTIAL B gcd certified')
    if len(bg)!=2:raise RuntimeError('Expected linear B graph, got degree '+str(len(bg)-1))
    b0=-bg[0];D=coeffB(parse(core['A_denominator'],c,core['names']))[0];C=coeffB(parse(core['A_constant'],c,core['names']))[0]
    a0=-red(C*inv(D));out['A0']=ser(a0);out['B0']=ser(b0);save('PARTIAL exact A/B graph certified');report('A/B graph')
    mat=load('guard_module_'+line+'_d3_rank'+('_subset' if line=='g_2' else '')+'.json.gz');mc=fmpq_mpoly_ctx.get(mat['names'],ordering=Ordering.lex)
    def evalAB(f):
        aa=[one];bb=[one];zs=[one]
        for _ in range(max(f.degrees()[0],0)):aa.append(red(aa[-1]*a0))
        for _ in range(max(f.degrees()[1],0)):bb.append(red(bb[-1]*b0))
        for _ in range(max(f.degrees()[2],0)):zs.append(red(zs[-1]*zz))
        value=zero
        for m,co in f.to_dict().items():value+=co*red(aa[m[0]]*bb[m[1]]*zs[m[2]])
        return red(value)
    MM=[[evalAB(parse(q,mc,mat['names'])) for q in row['coefficients']] for row in mat['linear_rows']]
    n=len(MM[0]);inds=hint['kernel']['rows'];free=hint['kernel']['free_index']
    def det(rows):
        ans=zero;k=len(rows)
        for pp in itertools.permutations(range(k)):
            q=one*((-1)**sum(pp[i]>pp[j] for i in range(k) for j in range(i+1,k)))
            for i,j in enumerate(pp):q=red(q*rows[i][j])
            ans+=q
        return red(ans)
    ww=[(-1)**j*det([[MM[i][k] for k in range(n) if k!=j] for i in inds]) for j in range(n)]
    iv=inv(ww[free]);direction=[red(q*iv) for q in ww]
    assert all(red(sum((x*y for x,y in zip(row,direction)),zero))==0 for row in MM)
    out['kernel']={'rows':inds,'free':free,'cofactors':ps(ww),'direction':ps(direction)};report('exact kernel')
    src=load('guard_offsets_'+line+'.json.gz');sc=fmpq_mpoly_ctx.get(src['names'],ordering=Ordering.lex)
    found=None;checks=[]
    for index in [0,1,3,7,8,10]:
        f=parse(src['rows'][index]['polynomial'],sc,src['names']);degree=max(sum(m[:n]) for m in f.to_dict());q=[zero]*(degree+1)
        for m,co in f.to_dict().items():
            value=co*red(a0**m[n]*b0**m[n+1]*zz**m[n+2])
            for j,k in enumerate(m[:n]):value=red(value*direction[j]**k)
            q[sum(m[:n])]+=value
        q=trim([red(v) for v in q]);checks.append({'index':index,'original_degree':degree,'polynomial':ps(q)});report('original row '+str(index)+' degree '+str(len(q)-1))
        if len(q)==2 and not q[0]:inv(q[1]);found=index;break
    out['original_checks']=checks
    if found is None:raise RuntimeError('No unit linear zero-constant row yet')
    out['forcing_row']=found;save('EXACT EMPTY NONZERO OFFSETS: original source row equals a unit times delta');report(out['status'])
except Exception as e:
    out['error']=str(e);save('UNRESOLVED: '+str(e));raise
