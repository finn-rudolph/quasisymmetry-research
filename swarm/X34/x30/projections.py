"""First exact pressure projections for eta^4=1 modes3,4 generic chart.

The input is the independently audited7eq5var h model. Pair minors
remove h; pressure pseudo-division uses its proved unit leading
coefficient. No conclusion about the final zero set is made here.
"""
import argparse,json,time,math,hashlib
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpq
ap=argparse.ArgumentParser();ap.add_argument('mode',type=int,choices=[2,3,4]);ap.add_argument('--pairs',default='01,02,03,04');a=ap.parse_args()
start=time.time();base=f'swarm/X34/x30/runs/resume_modes_eta1_n{a.mode}'
source=Path(base+'_h.json');d=json.loads(source.read_text());assert d['guards']==['x','w','w-1']
A=fmpq_mpoly_ctx.get(['h','p','w','x'],ordering='lex');B=fmpq_mpoly_ctx.get(['p','w','x'],ordering='lex');p,w,x=B.gens()
def drop(f,degree):return B.from_dict({tuple(m[1:]):c for m,c in f.to_dict().items() if m[0]==degree})
raw=[fmpq_mpoly(v,A) for v in d['equations'][:-1]]
assert all(m[0]==0 for m in raw[0].monoms()) and all(m[0]<=1 for f in raw[1:] for m in f.monoms())
F=drop(raw[0],0);rows=[(drop(f,1),drop(f,0)) for f in raw[1:]]
def degree(f):return max((int(m[0]) for m in f.monoms()),default=-1)
def coefficient(f,k):return B.from_dict({(0,m[1],m[2]):c for m,c in f.to_dict().items() if m[0]==k})
def clean(f):
    powers=[]
    for unit in (x,w,w-1):
        e=0
        while f:
            q,r=divmod(f,unit)
            if r:break
            f=q;e+=1
        powers.append(e)
    scalar=fmpq(1)
    if f:
        den=math.lcm(*(int(c.q) for c in f.coeffs()));f*=den
        content=math.gcd(*(abs(int(c.p)) for c in f.coeffs()))
        if f.coeffs()[0]<0:content=-content
        f/=content;scalar=fmpq(content,den)
    return f,powers,str(scalar)
fd=degree(F);lc=coefficient(F,fd);lrem,_,_=clean(lc);assert lrem and lrem.total_degree()==0
records=[]
for pair in a.pairs.split(','):
    i,j=map(int,pair);Ai,Bi=rows[i];Aj,Bj=rows[j];original=Ai*Bj-Aj*Bi
    E=original;quotient=B.constant(0);power=0
    while E and degree(E)>=fd:
        k=degree(E);leading=coefficient(E,k)
        E=lc*E-leading*p**(k-fd)*F;quotient=lc*quotient+leading*p**(k-fd);power+=1
    assert lc**power*original==quotient*F+E
    E,eunits,escale=clean(E)
    print('PAIR',pair,'pressure-reduced terms',len(E),'degrees',list(E.degrees()),flush=True)
    result=F.resultant(E,'p');result,runits,rscale=clean(result)
    assert all(m[0]==0 for m in result.monoms())
    rec={'mode':a.mode,'source':str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
         'pair':[i,j],'F':str(F),'pressure_leading':str(lc),'h_pair_minor':str(original),
         'pressure_pseudopower':power,'pressure_pseudoquotient':str(quotient),
         'E':str(E),'E_removed_units':eunits,'E_scale':escale,
         'resultant':str(result),'resultant_removed_units':runits,'resultant_scale':rscale,
         'guard_factors':['x','w','w-1'],'seconds':time.time()-start}
    body=json.dumps(rec,indent=2)+'\n';assert len(body)<1900000
    Path(base+'_resultant_p_'+pair+'.json').write_text(body);records.append(rec)
    print('EXACT RESULTANT',pair,'terms',len(result),'degrees',list(result.degrees()),'seconds',time.time()-start,flush=True)
text='sat,w,x\n0\n'+',\n'.join([rec['resultant'] for rec in records]+['sat*x*w^2-sat*x*w-1'])+'\n'
assert len(text)<1900000;Path(base+'_resultants.ms').write_text(text)
Path(base+'_resultants_manifest.json').write_text(json.dumps({'mode':a.mode,'pairs':[r['pair'] for r in records],
  'evidence':'exact necessary bivariate projections; no zero-set decision','seconds':time.time()-start},indent=2)+'\n')
print('EXACT FIRST PROJECTIONS COMPLETE',time.time()-start,flush=True)
