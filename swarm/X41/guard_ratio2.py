# Last updated 2026-11-22 18:17 by X41 (Codex), structural assistant
"""Light exact conditional F/G and H1/H2 specialization at g=2h; no GB."""
import argparse,gzip,json,subprocess,time,resource
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse,clear_substitution
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--hzero',action='store_true');ap.add_argument('--original',action='store_true');args=ap.parse_args()
tag=('guard_hzero' if args.hzero else 'guard_ratio2')+('_original' if args.original else '')
d=json.loads((H/'runs/quadratic_elimination.json').read_text());src=json.loads((H/'runs/candidate_presentation.json').read_text())
onames=d['names'];old=fmpq_mpoly_ctx.get(onames,ordering=Ordering.lex);h,g,X,Y=old.gens();one=old.constant(1)
names=['A','B','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,z=c.gens();zero=c.constant(0);newone=c.constant(1)
start=time.time()
def transform(s,W):
    original=parse(s,old,onames)
    if args.hzero:f=old.from_dict({mon:co for mon,co in original.to_dict().items() if mon[0]==0})
    else:f=clear_substitution(original,1,one,-2*h,old)
    out={};back={}
    for mon,co in f.to_dict().items():
        ih,ig,ix,iy=map(int,mon);assert (ih==0 if args.hzero else ig==0)
        gap=W-(ig if args.hzero else ih)-3*ix-5*iy;assert gap>=0 and gap%2==0
        key=(ix,iy,gap//2);assert key not in out;out[key]=co
        exponent=W-3*ix-5*iy-2*key[2]
        back[(0,exponent,ix,iy) if args.hzero else (exponent,0,ix,iy)]=co
    assert old.from_dict(back)==f
    return c.from_dict(out)
def coeff(f,index):
    groups={}
    for mon,co in f.to_dict().items():
        mm=list(mon);k=mm[index];mm[index]=0;groups.setdefault(k,{})[tuple(mm)]=co
    return [c.from_dict(groups.get(i,{})) for i in range(max(groups,default=0)+1)]
F=transform(d['F'],11);G=transform(d['G'],14)
cc,b,a=coeff(F,1);ell,ff,e=coeff(G,1);assert a.is_constant() and a
U=a*ff-e*b;V=a*ell-e*cc
assert a*G-e*F==U*B+V
R=(a*V*V-b*U*V+cc*U*U)/a
assert R==F.resultant(G,'B')
L=a*U*B-a*V+b*U
assert a*R==(U*U+e*L)*F-a*L*G
graph=U.resultant(V,'A')
gu,gf=graph.factor();gc=c.constant(gu)
for q,m in gf:gc*=q**m
assert gc==graph
print('GRAPH FACTORS',[(str(q),int(m)) for q,m in gf],flush=True)
rco=coeff(R,0);content=rco[0]
for rr in rco[1:]:content=content.gcd(rr)
print('F/G degrees',F.degrees(),G.degrees(),'R degrees',R.degrees(),'terms',len(R),'content',content,flush=True)
print('F',F,'G',G,flush=True)
print('U degree',U.degrees(),'V degree',V.degrees(),flush=True)
unit,factors=rco[-1].factor();print('LEADING FACTORS',[(str(q),int(m)) for q,m in factors],flush=True)
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'names':names,
     'F':str(F),'G':str(G),'a':str(a),'b':str(b),'c':str(cc),'e':str(e),'f':str(ff),'ell':str(ell),
     'U':str(U),'V':str(V),'R':str(R),'R_content':str(content),
     'resultant_membership_L':str(L),'graph_resultant':str(graph),
     'graph_factorization':[[str(q),int(m)] for q,m in gf],
     'R_leading':str(rco[-1]),'leading_factors':[[str(q),int(m)] for q,m in factors],'rows':[]}
for label in ['D[0,0,7]','D[6,0,1]']:
    if args.original:
        direct=json.loads((H/'runs/candidate_forward_reduce.json').read_text())
        s=next(r['H'] for r in direct['nonzero_remainders'] if r['label']==label)
        raw=parse(s,old,onames)
        W=max(int(m[0]+m[1]+3*m[2]+5*m[3]) for m in raw.to_dict())
    else:s=next(r['poly'] for r in src['residual'] if r['stage']==11 and r['label']==label);W=18
    HH=transform(s,W);N=clear_substitution(HH,1,U,V,c)
    hc=coeff(HH,1);dy=len(hc)-1;T=zero
    for j in range(1,dy+1):
        for k in range(j):T+=hc[j]*U**(dy-j)*(U*B)**(j-1-k)*(-V)**k
    assert U**dy*HH-N==(U*B+V)*T
    print('BEGIN NORM',label,'H terms',len(HH),'N terms',len(N),'degrees',N.degrees(),flush=True)
    norm=R.resultant(N,'A')
    print('NORM',label,'zero',not norm,'degrees',norm.degrees(),'terms',len(norm),
          'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    out['rows'].append({'label':label,'H':str(HH),'N':str(N),'norm':str(norm),'weight':W,
                        'B_degree':dy,'clearing_quotient':str(T)})
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise SystemExit('light RSS bound')
N0=parse(out['rows'][0]['norm'],c,names);N1=parse(out['rows'][1]['norm'],c,names)
common=N0.gcd(N1)
if common:
    unit,fac=common.factor();check=c.constant(unit)
    for q,m in fac:check*=q**m
    assert check==common
    out['norm_gcd']=str(common);out['norm_gcd_factors']=[[str(q),int(m)] for q,m in fac]
    print('NORM GCD FACTORS',[(str(q),int(m)) for q,m in fac],flush=True)
else:out['norm_gcd']='0'
payload=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0)
assert len(payload)<2000000,len(payload)
(H/'runs'/(tag+'.json.gz')).write_bytes(payload)
print('DONE seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'bytes',len(payload),flush=True)
