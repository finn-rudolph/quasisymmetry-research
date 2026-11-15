"""Necessary projected condition independent of H, retaining its pivot branch."""
import pathlib,json,gzip,time,math,argparse
from flint import fmpq_mpoly_ctx,fmpq_mpoly
ap=argparse.ArgumentParser();ap.add_argument('--pair',default='012_013');a=ap.parse_args();b=pathlib.Path('swarm/X30/runs');C=fmpq_mpoly_ctx.get(['K','p','y','x'],ordering='lex');K,p,y,x=C.gens();ds=[json.load(gzip.open(b/('cert_exception2_minor_'+s+'.json.gz'),'rt')) for s in a.pair.split('_')];F=fmpq_mpoly(ds[0]['F'],C);E=[fmpq_mpoly(d['minor'],C) for d in ds];start=time.time()
def clean(f):
 powers=[]
 for unit in [x,y,y-1]:
  k=0
  while f:
   q,r=divmod(f,unit)
   if r:break
   f=q;k+=1
  powers.append(k)
 den=math.lcm(*(int(c.denominator) for c in f.coeffs()));content=math.gcd(*(abs(int(c*den)) for c in f.coeffs()))
 if f.coeffs()[0]<0:content=-content
 return f*(C.constant(den)/C.constant(content)),powers
R,ru=clean(E[0].resultant(E[1],'K'));print('GEOMETRY_RES_K',R.degrees(),len(R),'seconds',time.time()-start,flush=True)
G,gu=clean(F.resultant(R,'p'));print('GEOMETRY_RES_p',G.degrees(),len(G),'seconds',time.time()-start,flush=True)
out={'pair':a.pair,'resultantK':str(R),'resultantK_removed':ru,'resultant':str(G),'resultant_removed':gu,'guard':'x*y*(y-1)!=0'};blob=gzip.compress(json.dumps(out).encode(),mtime=0);assert len(blob)<1900000;(b/('cert_exception2_clean_pair'+a.pair+'.json.gz')).write_bytes(blob)
