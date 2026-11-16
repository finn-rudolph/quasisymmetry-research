"""X34: sorted exact lift generator with independently checkable output.

Run Python only through swarm/sw run X34. No model generation or changes to
source ideals. The lift is over Q when --prime 0, otherwise F_p. All outputs
are in swarm/X34. --export-only emits a complete Singular cluster job.
"""
import argparse,gzip,hashlib,json,os,resource,subprocess,sys,time
from pathlib import Path
from flint import fmpq_mpoly,fmpq_mpoly_ctx,nmod_mpoly,nmod_mpoly_ctx
sys.path.insert(0,'swarm/X13')
from artifacts import read_json,equations
OUT=Path('swarm/X34/x29');OUT.mkdir(exist_ok=True)
CHUNK=1300000

def load_model(path,prime,order):
 d=read_json(path);assert d.get('prime',0)==0
 names=d['variables'][::-1] if order=='reverse' else d['variables']
 C=fmpq_mpoly_ctx.get(names,ordering='degrevlex')
 raw=equations(d);fs=[fmpq_mpoly(s,C) for s in raw]
 permutation=sorted(range(len(fs)),key=lambda i:(int(fs[i].total_degree()),len(fs[i]),i))
 if prime:
  CP=nmod_mpoly_ctx.get(names,prime,ordering='degrevlex')
  polys=[CP.from_dict({m:int(c.numerator)*pow(int(c.denominator),-1,prime)%prime for m,c in f.to_dict().items()}) for f in fs]
 else:polys=fs
 return names,raw,[polys[i] for i in permutation],permutation

def main():
 ap=argparse.ArgumentParser();ap.add_argument('model');ap.add_argument('--tag',required=True);ap.add_argument('--prime',type=int,default=0)
 ap.add_argument('--seconds',type=int,default=180);ap.add_argument('--method',choices=['lift','liftstd'],default='liftstd')
 ap.add_argument('--order',choices=['reverse','natural'],default='reverse');ap.add_argument('--export-only',action='store_true')
 args=ap.parse_args();assert args.tag.replace('_','').isalnum();assert 1<=args.seconds<=10800
 stem=OUT/args.tag; names,raw,polys,perm=load_model(args.model,args.prime,args.order)
 body=f'ring r={args.prime},('+','.join(names)+'),dp;\nshort=0;\nideal I='+',\n'.join(map(str,polys))+';\n'
 if args.method=='liftstd':body+='matrix T;ideal G=liftstd(I,T);\nif(size(G)!=1 || G[1]!=1){print("NOT_UNIT");quit;}\n'
 else:body+='matrix T=lift(I,ideal(1));\n'
 body+='print("LIFT_RETURNED");\nint i,j,n,k;string s;\n'
 body+=(f'for(i=1;i<=nrows(T);i++){{s=string(T[i,1]);k=0;for(j=1;j<=size(s);j=j+{CHUNK}){{n=size(s)-j+1;if(n>{CHUNK}){{n={CHUNK};}}write("{stem}_m"+string(i)+"_part"+string(k)+".txt",s[j,n]);k++;}}write("{stem}_m"+string(i)+"_nparts.txt",string(k));}}\nprint("ALL_MULTIPLIERS_WRITTEN");quit;\n')
 # Chunked source files are plain contiguous byte slices and reassembled in a memfd.
 bs=body.encode();parts=[]
 for i,off in enumerate(range(0,len(bs),CHUNK)):
  p=Path(str(stem)+f'.sing.part{i:04d}');p.write_bytes(bs[off:off+CHUNK]);parts.append(str(p))
 manifest=dict(model=args.model,prime=args.prime,names=names,permutation=perm,
  input_equations_sha256=hashlib.sha256(json.dumps(raw).encode()).hexdigest(),
  source_sha256=hashlib.sha256(bs).hexdigest(),source_parts=parts,stem=str(stem),method=args.method,
  target='1',certificate_verified=False,scope='Precisely source model, no additional slices or guards')
 mp=Path(str(stem)+'.manifest.json');mp.write_text(json.dumps(manifest,indent=2))
 print('EXPORTED',mp,'variables',len(names),'equations',len(raw),'source_bytes',len(bs),flush=True)
 if args.export_only:return
 fd=os.memfd_create('X34_sorted_lift');os.write(fd,bs);os.lseek(fd,0,0)
 def limits():
  resource.setrlimit(resource.RLIMIT_CORE,(0,0));resource.setrlimit(resource.RLIMIT_FSIZE,(1900000,1900000))
 t=time.time()
 with open(str(stem)+'.solver.txt','w') as log:
  try:rc=subprocess.run(['Singular','-q',f'/proc/self/fd/{fd}'],stdout=log,stderr=subprocess.STDOUT,pass_fds=(fd,),timeout=args.seconds,preexec_fn=limits).returncode
  except subprocess.TimeoutExpired:rc=124
 os.close(fd)
 report=dict(returncode=rc,seconds=time.time()-t,manifest=str(mp),certificate_verified=False)
 Path(str(stem)+'.status.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
 if rc==0:
  verify=['swarm/sw','run','X34','swarm/X34/x29/verify_lift.py',str(mp)]
  # Current process exits before any separate verification; user/root invokes verifier.
  print('NEXT',' '.join(verify),flush=True)
if __name__=='__main__':main()
