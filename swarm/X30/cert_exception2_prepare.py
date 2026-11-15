"""Guard-complete necessary resultants for w=2y-2; never divide by D."""
import argparse,pathlib,json,gzip,time,math
from flint import fmpq_mpoly_ctx,fmpq_mpoly
ap=argparse.ArgumentParser();ap.add_argument('--triples',default='012,013,014,023');ap.add_argument('--resultants',action='store_true');a=ap.parse_args();base=pathlib.Path('swarm/X30/runs');lines=(base/'scope_exception2_system.ms').read_text().splitlines();assert lines[:2]==['sat,T,K2,K,p,y,x','0'];parts='\n'.join(lines[2:]).split(',');A=fmpq_mpoly_ctx.get(['T','K2','K','p','y','x'],ordering='lex');B=fmpq_mpoly_ctx.get(['K','p','y','x'],ordering='lex');K,p,y,x=B.gens();raw=[fmpq_mpoly(t.strip(),A) for t in parts[:-1]];start=time.time()
def drop(f,t,k):return B.from_dict({tuple(map(int,m[2:])):c for m,c in zip(f.monoms(),f.coeffs()) if m[0]==t and m[1]==k})
assert len(raw)==8 and all(m[:2]==(0,0) for f in raw[:2] for m in f.monoms());F=drop(raw[0],0,0);H=drop(raw[1],0,0);assert all(m[0]+m[1]<=1 for f in raw[2:] for m in f.monoms());rows=[(drop(f,0,1),drop(f,1,0),drop(f,0,0)) for f in raw[2:]]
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
print('F',F.degrees(),'H',H.degrees(),'rowdegrees',[z.degrees() for z in raw[2:]],flush=True)
for triple in a.triples.split(','):
 i,j,k=map(int,triple);ai,bi,ci=rows[i];aj,bj,cj=rows[j];ak,bk,ck=rows[k];E=ai*(bj*ck-cj*bk)-bi*(aj*ck-cj*ak)+ci*(aj*bk-bj*ak);E,units,c=clean(E);out={'triple':triple,'minor':str(E),'removed_xy':units,'removed_content':str(c),'F':str(F),'H':str(H)};print('MINOR',triple,'degrees',E.degrees(),'terms',len(E),'seconds',time.time()-start,flush=True)
 if a.resultants:
  R=H.resultant(E,'K');R,ru,rc=clean(R);out.update(resultantK=str(R),resultantK_removed_xy=ru,resultantK_content=str(rc));print('RESULTANT_K',triple,'degrees',R.degrees(),'terms',len(R),'seconds',time.time()-start,flush=True)
  G=F.resultant(R,'p');G,gu,gc=clean(G);out.update(resultant=str(G),resultant_removed_xy=gu,resultant_content=str(gc));print('RESULTANT_p',triple,'degrees',G.degrees(),'terms',len(G),'seconds',time.time()-start,flush=True)
 data=gzip.compress(json.dumps(out).encode(),mtime=0);assert len(data)<1900000;(base/('cert_exception2_minor_'+triple+'.json.gz')).write_bytes(data)
