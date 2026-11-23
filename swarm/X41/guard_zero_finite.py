# Last updated 2026-11-22 21:23 by X41 (Codex), structural assistant
"""Finite-algebra modular diagnostic for every zero-offset parameter in its exact container.

Retains Euclidean/unit traces and cover candidates; no standalone Q conclusion.
"""
import argparse,gzip,json,time,subprocess,resource,hashlib
from pathlib import Path
from fractions import Fraction
from flint import nmod_poly,fmpq_poly,fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--line',choices=['g_m16','g_m8','g_2','g_8'],required=True)
ap.add_argument('--prime',type=int,default=65521);args=ap.parse_args();line=args.line;p=args.prime;start=time.time()
def load(s):return json.loads(gzip.decompress((H/'runs'/s).read_bytes()))
src=load('guard_zero_offsets_'+line+'.json.gz');bound=load('guard_explicit_'+line+'_zero.json.gz')
names=src['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,z=c.gens()
bc=fmpq_mpoly_ctx.get(bound['names'],ordering=Ordering.lex)
f=parse(bound['parameter_factors'][0]['polynomial'],bc,bound['names']);ww=[0]*(f.degrees()[-1]+1)
for m,co in f.to_dict().items():assert not any(m[:-1]);ww[m[-1]]=co
Wq=fmpq_poly(ww);xq=fmpq_poly([0,1])
while not Wq[0]:Wq,rem=divmod(Wq,xq);assert not rem
Wq/=Wq[Wq.degree()];Wq/=Wq.gcd(Wq.derivative())
denoms=0
def scalar(q):
    global denoms
    q=Fraction(str(q));assert q.denominator%p,'Nonunit rational input denominator';denoms+=1
    return q.numerator%p*pow(q.denominator%p,-1,p)%p
def poly(q):return nmod_poly([scalar(a) for a in q],p)
W=poly(Wq.coeffs());zero=poly([]);one=poly([1]);zz=poly([0,1]);units=[];traces=[];cache={}
def red(a):return a%W
def serial(a):return [int(t) for t in a.coeffs()]
def ps(a):return [serial(t) for t in a]
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'line':line,'prime':p,
     'W_rational_low_first':[str(t) for t in Wq.coeffs()],'W_modular_low_first':serial(W),
     'scope':'MODULAR DIAGNOSTIC; any characteristic-zero inference requires the separately checked finite-cover proof.'}
def save(status):
    out.update({'status':status,'units':units,'euclidean_traces':traces,'p_unit_input_denominators':denoms})
    raw=(json.dumps(out,separators=(',',':'))+'\n').encode();packed=gzip.compress(raw,mtime=0);tag='guard_zero_finite_'+line+'_p'+str(p)
    if len(packed)>=1900000:
        parts=[]
        for i,k in enumerate(range(0,len(raw),1600000)):
            name=tag+'_part'+str(i).zfill(3)+'.txt.gz';block=gzip.compress(raw[k:k+1600000],mtime=0)
            assert len(block)<1900000;(H/'runs'/name).write_bytes(block);parts.append({'file':name,'sha256':hashlib.sha256(block).hexdigest()})
        packed=gzip.compress(json.dumps({'serialized_json_parts':parts,'serialized_sha256':hashlib.sha256(raw).hexdigest()}).encode(),mtime=0)
    (H/'runs'/(tag+'.json.gz')).write_bytes(packed)
def monitor(s):
    rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(s,'seconds',round(time.time()-start,3),'rss',rss,flush=True)
    if rss>200000:raise RuntimeError('Light RSS boundary')
def inv(a):
    a=red(a);key=tuple(serial(a))
    if key in cache:return cache[key]
    gg,s,t=a.xgcd(W)
    if gg!=1:
        out['nonunit']={'element':serial(a),'gcd':serial(gg)}
        raise RuntimeError('Finite parameter algebra requires splitting; gcd degree '+str(gg.degree()))
    assert a*s+W*t==1
    q,s=divmod(s,W);t+=q*a;assert a*s+W*t==1
    units.append({'element':serial(a),'inverse':serial(s),'bezout_W':serial(t)});cache[key]=s;return s
def trim(v):
    while v and not v[-1]:v.pop()
    return v
def add(a,b):return trim([red((a[i] if i<len(a) else zero)+(b[i] if i<len(b) else zero)) for i in range(max(len(a),len(b)))])
def neg(a):return [-v for v in a]
def mul(a,b):
    if not a or not b:return []
    out=[zero]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b):out[i+j]+=v*w
    return trim([red(q) for q in out])
def scale(a,s):return trim([red(q*s) for q in a])
def divide(a,b):
    a=list(a);q=[];s=inv(b[-1])
    while a and len(a)>=len(b):
        term=[zero]*(len(a)-len(b))+[red(a[-1]*s)];q=add(q,term);a=add(a,neg(mul(term,b)))
    return q,a
def gcd(a,b,label):
    initial=[ps(a),ps(b)];qs=[];ss=[]
    while b:
        q,r=divide(a,b);assert add(mul(q,b),r)==a
        s=inv(r[-1]) if r else one;qs.append(ps(q));ss.append(serial(s));a,b=b,scale(r,s)
    s=inv(a[-1]);g=scale(a,s)
    traces.append({'label':label,'initial':initial,'quotients':qs,'remainder_scales':ss,'final_scale':serial(s),'gcd':ps(g)})
    monitor(label+' gcd degree '+str(len(g)-1));return g
def coeffA(f):
    dd={}
    for m,co in f.to_dict().items():
        assert m[1]==0
        dd.setdefault(m[0],{})[m[2]]=co
    out=[]
    for k in range(max(dd,default=-1)+1):
        d=dd.get(k,{});vals=[0]*(max(d,default=-1)+1)
        for j,co in d.items():vals[j]=co
        out.append(red(poly(vals)))
    return trim(out)
def atA(f,a0):
    ap=[one];zp=[one]
    for _ in range(max(f.degrees()[0],0)):ap.append(red(ap[-1]*a0))
    for _ in range(max(f.degrees()[2],0)):zp.append(red(zp[-1]*zz))
    dd={}
    for m,co in f.to_dict().items():dd[m[1]]=dd.get(m[1],zero)+scalar(co)*red(ap[m[0]]*zp[m[2]])
    return trim([red(dd.get(k,zero)) for k in range(max(dd,default=-1)+1)])
try:
    planes=[parse(r['polynomial'],c,names) for r in src['B_resultants']]
    pp=[coeffA(f) for f in planes];out['A_planes']=[ps(f) for f in pp]
    inv(pp[0][-1]);out['A_cover_source_index']=0;out['A_cover_degree']=len(pp[0])-1
    common=scale(pp[0],inv(pp[0][-1]))
    for i,q in enumerate(pp[1:]):common=gcd(common,q,'A '+str(i+1))
    out['A_gcd']=ps(common)
    if len(common)==1:save('MODULAR EMPTY: necessary plane equations generate the unit ideal in the finite cover');raise SystemExit()
    if len(common)!=2:save('UNRESOLVED: A gcd degree '+str(len(common)-1));raise SystemExit()
    a0=-common[0];out['A0']=serial(a0);save('PARTIAL: A coordinate certified modulo p')
    inv(zz);out['z_unit_on_parameter_cover']=True
    rows=[parse(r['polynomial'],c,names) for r in src['source_polynomials']]
    bg=[];used=[]
    for i,f in enumerate(rows):
        q=atA(f,a0);used.append({'source_index':i,'polynomial':ps(q),'original_B_degree':int(f.degrees()[1])})
        if not q:continue
        if not bg:
            inv(q[-1]);assert len(q)-1==f.degrees()[1],'B cover lost original leading degree'
            out['B_cover_source_index']=i;bg=scale(q,inv(q[-1]))
        else:bg=gcd(bg,q,'B original '+str(i))
        if len(bg)<=2:break
    out['original_B_rows']=used;out['B_gcd']=ps(bg)
    if len(bg)==2:
        b0=-bg[0];out['B0']=serial(b0);outer=W;checks=[]
        for i,f in enumerate(rows):
            q=atA(f,a0);value=zero
            for co in reversed(q):value=red(value*b0+co)
            gg,ss,tt=outer.xgcd(value);assert gg==ss*outer+tt*value
            checks.append({'source_index':i,'residual':serial(value),'previous_modulus':serial(outer),
                           'bezout_previous':serial(ss),'bezout_residual':serial(tt),'new_modulus':serial(gg)})
            outer=gg;monitor('ORIGINAL '+str(i)+' surviving parameter degree '+str(outer.degree()))
            if outer==1:break
        out['parameter_intersection_trace']=checks;out['surviving_parameter_polynomial']=serial(outer)
        if outer==1:bg=[one]
    save('MODULAR EMPTY: all original zero-offset rows have unit B gcd' if len(bg)==1 else 'UNRESOLVED: original B gcd degree '+str(len(bg)-1))
    monitor(out['status'])
except Exception as e:
    out['error']=str(e);save('UNRESOLVED: '+str(e));raise
