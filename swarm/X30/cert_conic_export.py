"""Generic exact conic transformation for X28's eta=-1 localized ideals."""
import argparse,json,pathlib,re
from flint import fmpq_mpoly_ctx,fmpq_mpoly
ap=argparse.ArgumentParser();ap.add_argument('source');ap.add_argument('--tag',default='cert_conic_minors');a=ap.parse_args();assert re.fullmatch(r'cert_[A-Za-z0-9_]+',a.tag)
src=pathlib.Path(a.source).read_text();old=re.search(r'ring r=0,\(([^)]+)\)',src)[1].split(',');assert old[0]=='sat';old=old[1:];other=[v for v in old if v not in ['x','w']];new=other+['x','y','q'];xi=old.index('x');wi=old.index('w');oi=[old.index(v) for v in other]
A=fmpq_mpoly_ctx.get(old,ordering='degrevlex');B=fmpq_mpoly_ctx.get(new,ordering='degrevlex');eqs=src.split('ideal I=',1)[1].split(';',1)[0].split(',');assert 'sat' in eqs[-1];eqs=eqs[:-1];result=[];shifts=[]
for expr in eqs:
 f=fmpq_mpoly(expr,A);shift=max(0,max((m[wi]+1)//2-m[xi] for m in f.monoms()));terms={}
 for m,c in zip(f.monoms(),f.coeffs()):terms[tuple(m[k] for k in oi)+(m[xi]-(m[wi]+1)//2+shift,m[wi]%2,m[wi]//2)]=c
 g=B.from_dict(terms);check={}
 for m,c in zip(g.monoms(),g.coeffs()):
  mm=[0]*len(old)
  for k,l in enumerate(oi):mm[l]=m[k]
  mm[xi]=sum(m[-3:]);mm[wi]=m[-2]+2*m[-1];check[tuple(mm)]=c
 assert A.from_dict(check)==f*fmpq_mpoly('x',A)**shift
 result.append(str(g));shifts.append(int(shift));print('degrees',int(f.total_degree()),int(g.total_degree()),'terms',len(g),'shift',shift)
result+=['y^2-x*q','s0*y^2-s0*x*y-1'];out={'variables':['s0']+new,'equations':result,'source':a.source,'x_shifts':shifts,'substitution':{'y':'x*w','q':'x*w^2','s0_new':'sat_old/x'}};b=pathlib.Path('swarm/X30/runs')
(b/(a.tag+'.json')).write_text(json.dumps(out,indent=2));(b/(a.tag+'.sing')).write_text('ring r=0,('+','.join(out['variables'])+'),dp;\nideal I='+',\n'.join(result)+';\n');print('EXACT_SUBSTITUTION_PASS')
