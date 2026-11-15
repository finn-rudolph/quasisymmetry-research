"""Invertible pressure/axis coordinate probes, preserving every guard.

Run via sw. This exporter does not decide any zero set. Each polynomial is
substituted term by term and cleared only by a power of the guarded y.
"""
import argparse,gzip,json,math,time
from pathlib import Path
from flint import fmpq_mpoly,fmpq_mpoly_ctx
ap=argparse.ArgumentParser();ap.add_argument('--pressure',choices=['scale','pivot'],default='pivot')
ap.add_argument('--shift-axis',action='store_true');a=ap.parse_args();start=time.time()
d=json.loads(gzip.decompress(Path('swarm/X30/runs/generic_h.json.gz').read_bytes()))
old=fmpq_mpoly_ctx.get(tuple(d['variables']),ordering='degrevlex')
names=('sat','h','v','W','x','y');ctx=fmpq_mpoly_ctx.get(names,ordering='degrevlex')
sat,h,v,W,x,y=ctx.gens();wnum=W+2*y-2 if a.shift_axis else W
if a.pressure=='scale':pnum=v;scalar=1
else:
 pnum=v+3*x*x*(y-1)-24*wnum*x*(y-1)+50*x*y*y-82*x*y+32*x+4*y
 scalar=2
polys=[];records=[]
for i,txt in enumerate(d['equations']):
 f=fmpq_mpoly(txt,old);mon=f.to_dict();pd=max(m[2] for m in mon)
 pp=[pnum**k for k in range(pd+1)];wp=[wnum**k for k in range(max(m[3] for m in mon)+1)]
 g=ctx.constant(0)
 for m,c in mon.items():
  z=(m[0],m[1],0,0,m[4],m[5]+2*(pd-m[2]))
  g+=ctx.from_dict({z:c*scalar**(pd-m[2])})*pp[m[2]]*wp[m[3]]
 assert g
 ym=min(m[5] for m in g.to_dict());g=g/(y**ym)
 den=math.lcm(*(int(c.q) for c in g.coeffs()));g*=den
 content=math.gcd(*(abs(int(c.p)) for c in g.coeffs()));g/=content
 polys.append(str(g));records.append({'row':i,'source_terms':len(f),'terms':len(g),'degree':int(g.total_degree()),
  'pdegree':int(pd),'removed_y':int(ym),'rational_multiplier':str(den)+'/'+str(content)})
 print(records[-1],flush=True)
stem='swarm/X30/runs/generic_'+a.pressure+('_shift' if a.shift_axis else '')
text=','.join(names)+'\n0\n'+',\n'.join(polys)+'\n';assert len(text)<1900000
Path(stem+'.ms').write_text(text)
meta={'source':'generic_h.json.gz','variables':names,'pressure_numerator':str(pnum),'pressure_denominator':str(scalar*y*y),
 'w':str(wnum),'rows':records,'seconds':time.time()-start,'evidence':'invertible substitution on y!=0; no solve asserted'}
Path(stem+'.json').write_text(json.dumps(meta,indent=2));print('COMPLETE',stem,'bytes',len(text),'seconds',time.time()-start)
