"""Exact necessary augmented minors on all-eta w=2y-1, no new guard."""
import argparse,pathlib,json,gzip,time,math,itertools
from flint import fmpq_mpoly_ctx,fmpq_mpoly
ap=argparse.ArgumentParser();ap.add_argument('--triples',default='012,013,014,023');ap.add_argument('--resultants',action='store_true');a=ap.parse_args();base=pathlib.Path('swarm/X30/runs');lines=(base/'scope_exception1_system.ms').read_text().splitlines();assert lines[:2]==['sat,T,K2,q,y,x','0'];parts='\n'.join(lines[2:]).split(',');A=fmpq_mpoly_ctx.get(['T','K2','q','y','x'],ordering='lex');B=fmpq_mpoly_ctx.get(['q','y','x'],ordering='lex');q,y,x=B.gens();raw=[fmpq_mpoly(t.strip(),A) for t in parts[:-1]];start=time.time()
def drop(f,t,k):return B.from_dict({tuple(map(int,m[2:])):c for m,c in zip(f.monoms(),f.coeffs()) if m[0]==t and m[1]==k})
assert len(raw)==7 and all(m[:2]==(0,0) for m in raw[0].monoms());F=drop(raw[0],0,0);assert all(m[0]+m[1]<=1 for f in raw[1:] for m in f.monoms());rows=[(drop(f,0,1),drop(f,1,0),drop(f,0,0)) for f in raw[1:]]
def clean(f):
 units=[]
 for unit in [x,y]:
  k=0
  while f:
   z,r=divmod(f,unit)
   if r:break
   f=z;k+=1
  units.append(k)
 c=0
 for v in f.coeffs():assert v.denominator==1;c=math.gcd(c,abs(int(v)))
 if f and f.coeffs()[0]<0:c=-c
 if c:f=f/fmpq_mpoly(str(c),B)
 return f,units,c
print('F',F.degrees(),'qleading',B.from_dict({(0,int(m[1]),int(m[2])):c for m,c in zip(F.monoms(),F.coeffs()) if m[0]==3}),flush=True)
print('GLOBALPIVOT',rows[0][0]+(2*y-1)*rows[0][1],flush=True)
for triple in a.triples.split(','):
 i,j,k=map(int,triple);ai,bi,ci=rows[i];aj,bj,cj=rows[j];ak,bk,ck=rows[k];E=ai*(bj*ck-cj*bk)-bi*(aj*ck-cj*ak)+ci*(aj*bk-bj*ak);E,units,c=clean(E);out={'triple':triple,'minor':str(E),'removed_xy':units,'removed_content':str(c),'F':str(F)};print('MINOR',triple,'degrees',E.degrees(),'terms',len(E),'seconds',time.time()-start,flush=True)
 if a.resultants:
  R=F.resultant(E,'q');R,ru,rc=clean(R);out.update(resultant=str(R),resultant_removed_xy=ru,resultant_content=str(rc));print('RESULTANT',triple,'degrees',R.degrees(),'terms',len(R),'seconds',time.time()-start,flush=True)
 data=gzip.compress(json.dumps(out).encode(),mtime=0);assert len(data)<1900000;(base/('cert_exception1_minor_'+triple+'.json.gz')).write_bytes(data)
