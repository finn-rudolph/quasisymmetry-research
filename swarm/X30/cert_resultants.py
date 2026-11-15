"""Necessary resultants with only established x,w,w-1 unit factors removed."""
import argparse,json,pathlib,time,math
from flint import fmpq_mpoly_ctx,fmpq_mpoly
ap=argparse.ArgumentParser();ap.add_argument('--stage',type=int,default=1);ap.add_argument('--pairs',default='01,02,03,04');a=ap.parse_args();b=pathlib.Path('swarm/X30/runs');start=time.time()
A=fmpq_mpoly_ctx.get(['h','P','x','w'],ordering='lex');B=fmpq_mpoly_ctx.get(['P','x','w'],ordering='lex');P,x,w=B.gens();text=pathlib.Path('swarm/X28/runs/circular_parametric_linear_reduced.sing').read_text();parts=text.split('ideal I=',1)[1].split(';',1)[0].split(',')[:-1];old=[fmpq_mpoly(e.strip(),A) for e in parts]
def drop(f,power):return B.from_dict({tuple(map(int,m[1:])):c for m,c in zip(f.monoms(),f.coeffs()) if m[0]==power})
assert all(m[0]==0 for m in old[0].monoms())
assert all(m[0]<=1 for f in old[1:] for m in f.monoms())
F=drop(old[0],0);rows=[(drop(f,1),drop(f,0)) for f in old[1:]]
def coefficient(f,k):return B.from_dict({(0,int(m[1]),int(m[2])):c for m,c in zip(f.monoms(),f.coeffs()) if m[0]==k})
assert max(m[0] for m in F.monoms())==3 and coefficient(F,3)==9*w**3
def clean(f):
 powers=[]
 for unit in [x,w,w-1]:
  power=0
  while f:
   q,r=divmod(f,unit)
   if r:break
   f=q;power+=1
  powers.append(power)
 if f:
  content=0
  for c in f.coeffs():
   assert c.denominator==1
   content=math.gcd(content,abs(int(c.numerator)))
  if f.coeffs()[0]<0:content=-content
  f=f/fmpq_mpoly(str(content),B)
 return f,powers
if a.stage==1:
 out=[]
 for pair in a.pairs.split(','):
  i,j=map(int,pair);Ai,Bi=rows[i];Aj,Bj=rows[j];E=Ai*Bj-Aj*Bi
  for k in range(max(int(m[0]) for m in E.monoms()),2,-1):E=9*w**3*E-coefficient(E,k)*P**(k-3)*F
  E,units=clean(E);print('PAIR',pair,'Eterms',len(E),'Edegrees',E.degrees(),'seconds',time.time()-start,flush=True)
  R=F.resultant(E,'P');R,runits=clean(R);print('RESULTANT',pair,'terms',len(R),'degrees',R.degrees(),'seconds',time.time()-start,flush=True)
  rec={'pair':pair,'E':str(E),'E_removed_units':units,'resultant':str(R),'resultant_removed_units':runits};out.append(rec);path=b/('cert_resultant_P_'+pair+'.json');val=json.dumps(rec,indent=2);assert len(val)<1900000;path.write_text(val)
 (b/'cert_resultant_P_manifest.json').write_text(json.dumps([r['pair'] for r in out]))
else:
 pairs=a.pairs.split(',');G=[fmpq_mpoly(json.load(open(b/('cert_resultant_P_'+pair+'.json')))['resultant'],B) for pair in pairs];common=None;out=[]
 for i in range(1,len(G)):
  print('SECOND_BEGIN',pairs[0],pairs[i],flush=True)
  R=G[0].resultant(G[i],'w');R,units=clean(R);print('SECOND_RESULTANT',pairs[0],pairs[i],'terms',len(R),'degrees',R.degrees(),'seconds',time.time()-start,flush=True)
  rec={'pairs':[pairs[0],pairs[i]],'resultant':str(R),'removed_units':units};val=json.dumps(rec,indent=2);assert len(val)<1900000;(b/('cert_resultant_x_'+pairs[0]+'_'+pairs[i]+'.json')).write_text(val)
  common=R if common is None else common.gcd(R);print('COMMON',common,'seconds',time.time()-start,flush=True)
  if common.is_one():break
