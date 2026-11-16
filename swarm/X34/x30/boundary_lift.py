"""Produce Singular lifts and verify over Q independently using FLINT."""
import argparse,json,subprocess,time,gzip,resource
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
ap=argparse.ArgumentParser();ap.add_argument('mode',type=int);ap.add_argument('w',type=int);ap.add_argument('--seconds',type=int,default=120);ap.add_argument('--verify-only',action='store_true');a=ap.parse_args()
b=Path(f'swarm/X34/x30/runs/resume_modes_eta1_n{a.mode}_w{a.w}');d=json.loads(Path(str(b)+'.json').read_text());names=d['variables'];eqs=d['equations'];stem=str(b)+'_lift';start=time.time()
if not a.verify_only:
 script='ring r=0,('+','.join(names)+'),dp;\nideal I='+',\n'.join(eqs)+';\nmatrix T=lift(I,ideal(1));\nprint("LIFT_RETURNED");\n'
 script+=f'int i;for(i=1;i<=nrows(T);i++){{write("{stem}_"+string(i)+".txt",string(T[i,1]));}}\nquit;\n';Path(stem+'.sing').write_text(script)
 def limits():resource.setrlimit(resource.RLIMIT_FSIZE,(1900000,1900000))
 with open(stem+'.txt','w') as log:
  try:rc=subprocess.run(['Singular','-q',stem+'.sing'],stdout=log,stderr=subprocess.STDOUT,timeout=a.seconds,preexec_fn=limits).returncode
  except subprocess.TimeoutExpired:rc=124
 print('LIFT',a.mode,a.w,rc,time.time()-start,flush=True)
 if rc:raise SystemExit(rc)
C=fmpq_mpoly_ctx.get(names,ordering='degrevlex');summ=C.constant(0);nn=0
for i,e in enumerate(eqs,1):
 path=Path(f'{stem}_{i}.txt');gz=Path(str(path)+'.gz');value=path.read_text().strip() if path.exists() else gzip.decompress(gz.read_bytes()).decode().strip();coeff=fmpq_mpoly(value,C);summ+=coeff*fmpq_mpoly(e,C);nn+=len(coeff);gz.write_bytes(gzip.compress(value.encode(),mtime=0));path.unlink(missing_ok=True)
assert summ.is_one(),str(summ)
rec={'mode':a.mode,'w':a.w,'guard':'x!=0','verified':True,'identity':'sum_i h_i*f_i=1 over Q','terms':nn,'seconds':time.time()-start};Path(stem+'.verify.json').write_text(json.dumps(rec,indent=2)+'\n');print('BOUNDARY_LIFT_PASS',rec,flush=True)
