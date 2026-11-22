# Last updated 2026-11-22 17:29 by X41 (Codex), structural assistant
"""Light exact norms for the conditional stage11 family at g=-6h; no GB."""
import gzip,json,subprocess,time,resource
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse,clear_substitution
H=Path(__file__).resolve().parent
d=json.loads((H/'runs/quadratic_elimination.json').read_text())
p=json.loads((H/'runs/candidate_presentation.json').read_text())
onames=d['names'];old=fmpq_mpoly_ctx.get(onames,ordering=Ordering.lex);h,g,X,Y=old.gens();one=old.constant(1)
names=['A','B','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);A,B,z=c.gens();zero=c.constant(0);newone=c.constant(1)
start=time.time()
def transform(text,W):
    f=clear_substitution(parse(text,old,onames),1,one,6*h,old)
    terms={};back={}
    for mon,co in f.to_dict().items():
        ih,ig,ix,iy=map(int,mon);assert ig==0
        gap=W-ih-3*ix-5*iy;assert gap>=0 and gap%2==0
        key=(ix,iy,gap//2);assert key not in terms;terms[key]=co
        back[(W-3*ix-5*iy-2*key[2],0,ix,iy)]=co
    assert old.from_dict(back)==f
    return c.from_dict(terms)
def coeff(f,index):
    groups={}
    for mon,co in f.to_dict().items():
        mm=list(mon);k=mm[index];mm[index]=0;groups.setdefault(k,{})[tuple(mm)]=co
    return [c.from_dict(groups.get(i,{})) for i in range(max(groups,default=0)+1)]
F=transform(d['F'],11);G=transform(d['G'],14)
cc,b=coeff(F,1);ell,ff,e=coeff(G,1)
P=e*cc**2-ff*b*cc+ell*b*b
leading=coeff(P,0)[8];assert leading.is_constant();P=P/leading
assert P.degrees()[0]==8
Delta=314876+9833*z-207*z*z
graph=b.resultant(cc,'A');assert not any(graph.degrees()[:2])
graph=graph/graph.leading_coefficient()
def divmod_A(f,p):
    q=zero;lp=coeff(p,0)[p.degrees()[0]]
    assert lp.is_constant()
    while f and f.degrees()[0]>=p.degrees()[0]:
        power=f.degrees()[0];lc=coeff(f,0)[power]
        term=lc/lp*A**(power-p.degrees()[0]);q+=term;f-=term*p
    return q,f
rows=[]
for label in ['D[0,0,7]','D[6,0,1]']:
    source=next(r['poly'] for r in p['residual'] if r['stage']==11 and r['label']==label)
    HH=transform(source,18);N=clear_substitution(HH,1,b,cc,c);q,r=divmod_A(N,P)
    assert N==q*P+r
    hc=coeff(HH,1);dy=len(hc)-1;T=zero
    for j in range(1,dy+1):
        for k in range(j):T+=hc[j]*b**(dy-j)*(b*B)**(j-1-k)*(-cc)**k
    assert b**dy*HH-N==F*T
    print('BEGIN',label,'raw terms',len(HH),'Nterms',len(N),'remainder terms',len(r),
          'degrees',r.degrees(),'seconds',round(time.time()-start,3),flush=True)
    norm=P.resultant(r,'A')
    assert norm and not any(norm.degrees()[:2])
    print('NORM',label,'degreez',norm.degrees()[2],'terms',len(norm),
          'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    rows.append({'label':label,'H':str(HH),'N':str(N),'quotient':str(q),'remainder':str(r),'norm':str(norm),
                 'B_degree':dy,'denominator_clearing_quotient':str(T),
                 'identity':'b^B_degree*H-N = F*denominator_clearing_quotient'})
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise SystemExit('Light work RSS bound; preserve main run')
n0=parse(rows[0]['norm'],c,names);n1=parse(rows[1]['norm'],c,names);common=n0.gcd(n1)
unit,factors=common.factor();rebuilt=c.constant(unit)
for f,power in factors:rebuilt*=f**power
assert rebuilt==common
print('COMMON NORMS degree',common.degrees()[2],'factors',[(str(f),int(power)) for f,power in factors],flush=True)
rest=common;removed=[]
for factor,label in [(z,'z'),(Delta,'Delta'),(graph,'graph')]:
    count=0
    while not rest.gcd(factor).is_constant():
        div=rest.gcd(factor);rest=rest/div;count+=1
    if count:removed.append([label,count])
print('REGULAR-CHART REMAINDER',rest,'removed',removed,flush=True)
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),
     'names':names,'F':str(F),'G':str(G),'b':str(b),'c':str(cc),'e':str(e),'f':str(ff),'ell':str(ell),
     'P8_monic':str(P),'Delta':str(Delta),'graph_Q8':str(graph),'rows':rows,
     'common_norm':str(common),'common_factorization':[[str(f),int(power)] for f,power in factors],
     'removed_chart_factors':removed,'regular_chart_common':str(rest),
     'scope':'Necessary exact norms on z*Delta*graph!=0; Delta and graph charts must still be treated separately.'}
payload=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0)
assert len(payload)<2000000,len(payload)
(H/'runs/gamma_minus6.json.gz').write_bytes(payload)
print('DONE seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'bytes',len(payload),flush=True)
