"""Explicit y!=1 branch only; y=1 has separate exact certificate."""
import gzip,json,pathlib,argparse
from flint import fmpq_mpoly_ctx,fmpq_mpoly
b=pathlib.Path('swarm/X30/runs');C=fmpq_mpoly_ctx.get(['x','y'],ordering='lex');x,y=C.gens()
ap=argparse.ArgumentParser();ap.add_argument('--triples',default='012,013,014,023');args=ap.parse_args()
for pair in args.triples.split(','):
 d=json.load(gzip.open(b/('cert_exception2_minor_'+pair+'.json.gz'),'rt'));f=fmpq_mpoly(d['resultant'],C);k=0
 while f:
  q,r=divmod(f,y-1)
  if r:break
  f=q;k+=1
 out={'triple':pair,'source':'cert_exception2_minor_'+pair+'.json.gz','resultant':str(f),'removed_y_minus_one':k,'guard':'x*y*(y-1)!=0; y=1 separately excluded'};(b/('cert_exception2_clean_'+pair+'.json.gz')).write_bytes(gzip.compress(json.dumps(out).encode(),mtime=0));print(pair,'removed',k,'degrees',f.degrees(),'terms',len(f))
