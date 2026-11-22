# Last updated 2026-11-22 18:17 by X41 (Codex), structural assistant
"""Exact Euclidean certificates over Q[z]/(Q8), including vertical B fibres."""
import argparse,gzip,json,subprocess,time,resource,hashlib
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--ratio2',action='store_true');ap.add_argument('--hzero-original',action='store_true');args=ap.parse_args()
assert not (args.ratio2 and args.hzero_original)
quadratic=args.ratio2 or args.hzero_original
source='guard_hzero_original' if args.hzero_original else ('guard_ratio2' if args.ratio2 else 'gamma_minus6')
tag='gamma_hzero_original_exception' if args.hzero_original else ('gamma_ratio2_exception' if args.ratio2 else 'gamma_minus6_exception')
d=json.loads(gzip.decompress((H/'runs'/(source+'.json.gz')).read_bytes()))
names=d['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,z=c.gens();zero=c.constant(0);one=c.constant(1)
if quadratic:Q=max((parse(s,c,names) for s,m in d['norm_gcd_factors']),key=lambda p:p.degrees()[2])
else:Q=parse(d['graph_Q8'],c,names)
assert Q.degrees()==(0,0,15 if args.hzero_original else (14 if args.ratio2 else 8))
Q=Q/Q.leading_coefficient();start=time.time();inverse_cache={};inverse_records=[]
def zdivmod(a,b):
    out=zero
    while a and a.degrees()[2]>=b.degrees()[2]:
        t=(a.leading_coefficient()/b.leading_coefficient())*z**(a.degrees()[2]-b.degrees()[2])
        out+=t;a-=t*b
    return out,a
def red(a):return zdivmod(a,Q)[1]
def inv(a):
    a=red(a);assert a
    key=str(a)
    if key in inverse_cache:return inverse_cache[key]
    r0,r1=Q,a;s0,s1=one,zero;t0,t1=zero,one
    while r1:
        q,r=zdivmod(r0,r1);r0,r1=r1,r;s0,s1=s1,s0-q*s1;t0,t1=t1,t0-q*t1
    assert r0.is_constant(),('NONUNIT divisor requires parameter split',str(r0))
    s0=s0/r0;t0=t0/r0;assert s0*Q+t0*a==one
    ans=red(t0);assert red(ans*a)==one
    inverse_cache[key]=ans;inverse_records.append({'element':key,'inverse':str(ans),'bezout_Q':str(s0),'bezout_element':str(t0)})
    return ans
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
def pdivmod(a,b):
    a=list(a);out=[];ib=inv(b[-1])
    while len(a)>=len(b) and a:
        k=len(a)-len(b);t=red(a[-1]*ib);term=[zero]*k+[t]
        out=plus(out,term);a=plus(a,neg(times(term,b)))
    return trim(out),trim(a)
def pxgcd(a,b):
    aa,bb=a,b;r0,r1=a,b;s0,s1=[one],[];t0,t1=[],[one]
    while r1:
        q,r=pdivmod(r0,r1);r0,r1=r1,r;s0,s1=s1,plus(s0,neg(times(q,s1)));t0,t1=t1,plus(t0,neg(times(q,t1)))
        rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        print('EUCLID remaining degrees',len(r0)-1,len(r1)-1,'seconds',round(time.time()-start,3),'rss',rss,flush=True)
        if rss>200000:raise SystemExit('Light-work RSS bound; no conclusion from stop')
    unit=inv(r0[-1]);r0=scale(r0,unit);s0=scale(s0,unit);t0=scale(t0,unit)
    assert plus(times(s0,aa),times(t0,bb))==r0
    return r0,s0,t0
def coeff(f,index):
    groups={}
    for mon,co in f.to_dict().items():
        assert all(not mon[k] for k in [0,1] if k!=index)
        mm=list(mon);k=mm[index];mm[index]=0;groups.setdefault(k,{})[tuple(mm)]=co
    return trim([red(c.from_dict(groups.get(i,{}))) for i in range(max(groups,default=-1)+1)])
def aspoly(pp,var):return sum((q*var**i for i,q in enumerate(pp)),zero)
bb=coeff(parse(d['U' if quadratic else 'b'],c,names),0)
cc=coeff(parse(d['V' if quadratic else 'c'],c,names),0)
bcg,bcs,bct=pxgcd(bb,cc);assert len(bcg)==2 and bcg[-1]==one
a0=-bcg[0];print('COMMON b,c ROOT A0 terms',len(a0),flush=True)
P=coeff(parse(d['R' if quadratic else 'P8_monic'],c,names),0)
P_scale=inv(P[-1]);P=scale(P,P_scale)
Nsource=[coeff(parse(r['N' if quadratic else 'remainder'],c,names),0) for r in d['rows']]
Ndiv=[pdivmod(n,P) for n in Nsource];N=[r for q,r in Ndiv]
g01,s01,t01=pxgcd(P,N[0]);allg,sg,tg=pxgcd(g01,N[1])
comb=[times(sg,s01),times(sg,t01),tg]
assert plus(plus(times(comb[0],P),times(comb[1],N[0])),times(comb[2],N[1]))==allg
root=[-a0,one];assert allg==times(root,root)
print('THREE A POLYS gcd=(A-A0)^2 verified',flush=True)
def eval_A0(f):
    result={};powers=[one]
    for k in range(max(f.degrees()[0],0)):powers.append(red(powers[-1]*a0))
    for mon,co in f.to_dict().items():
        result[mon[1]]=result.get(mon[1],zero)+c.constant(co)*powers[mon[0]]*z**mon[2]
    return trim([red(result.get(i,zero)) for i in range(max(result,default=-1)+1)])
GG=eval_A0(parse(d['F' if quadratic else 'G'],c,names));HH=[eval_A0(parse(r['H'],c,names)) for r in d['rows']]
g01,s01,t01=pxgcd(GG,HH[0]);vg,sg,tg=pxgcd(g01,HH[1])
vcomb=[times(sg,s01),times(sg,t01),tg]
assert plus(plus(times(vcomb[0],GG),times(vcomb[1],HH[0])),times(vcomb[2],HH[1]))==vg
print('VERTICAL G,H1,H2 gcd degree',len(vg)-1,'value',str(aspoly(vg,B)),flush=True)
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'names':names,
     'Q8_monic':str(Q),'A0':str(a0),'bc_gcd':str(aspoly(bcg,A)),
     'source':source,'pair_labels':['U','V'] if quadratic else ['b','c'],
     'P_used':str(aspoly(P,A)),'P_scale':str(P_scale),
     'N_used':[str(aspoly(n,A)) for n in N],
     'N_division_quotients':[str(aspoly(q,A)) for q,r in Ndiv],
     'bc_bezout':[str(aspoly(bcs,A)),str(aspoly(bct,A))],
     'A_three_gcd':str(aspoly(allg,A)),'A_three_bezout':[str(aspoly(a,A)) for a in comb],
     'vertical_polys':[str(aspoly(a,B)) for a in [GG]+HH],
     'vertical_gcd':str(aspoly(vg,B)),'vertical_bezout':[str(aspoly(a,B)) for a in vcomb],
     'coefficient_unit_inverses':inverse_records,
     'scope':'Exact identities in Q[z]/(Q8); every coefficient inverse carries a Bezout certificate. All Q8 roots are treated together.'}
serialized=(json.dumps(out,separators=(',',':'))+'\n').encode()
payload=gzip.compress(serialized,mtime=0)
if len(payload)>=2000000:
    parts=[]
    for i,begin in enumerate(range(0,len(serialized),1700000)):
        name=tag+'_part'+str(i).zfill(3)+'.txt.gz'
        raw=gzip.compress(serialized[begin:begin+1700000],mtime=0)
        assert len(raw)<2000000
        (H/'runs'/name).write_bytes(raw)
        parts.append({'file':name,'sha256':hashlib.sha256(raw).hexdigest()})
    manifest={'updated':out['updated'],'serialized_json_parts':parts,
              'serialized_sha256':hashlib.sha256(serialized).hexdigest(),
              'restore':'gzip-decompress parts in listed order, concatenate bytes, then parse JSON'}
    payload=gzip.compress((json.dumps(manifest,separators=(',',':'))+'\n').encode(),mtime=0)
(H/'runs'/(tag+'.json.gz')).write_bytes(payload)
print('DONE bytes',len(payload),'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
