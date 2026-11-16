"""Bounded Singular lift of the reduced necessary ideal, exact flint verifier."""
import sys,json,time,resource,subprocess,gzip
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
source=Path(sys.argv[1]);seconds=int(sys.argv[2]);d=json.loads(source.read_text());stem=source.with_suffix('');names=d['active'][::-1];eqs=d['equations'];C=fmpq_mpoly_ctx.get(names,ordering='degrevlex')
script=stem.with_suffix('.lift.sing');out=stem.with_suffix('.lift.txt')
script.write_text('ring r=0,('+','.join(names)+'),dp;\nideal I='+',\n'.join(eqs)+';\nmatrix T=lift(I,ideal(1));\nint i;\nfor(i=1;i<=nrows(T);i++){write("'+str(stem)+'_h"+string(i)+".txt",string(T[i,1]));}\nprint("LIFT_DONE");quit;\n')
def limit():resource.setrlimit(resource.RLIMIT_FSIZE,(1900000,1900000))
start=time.time()
if '--verify-only' not in sys.argv:
 for i in range(1,len(eqs)+1):Path(str(stem)+f'_h{i}.txt').unlink(missing_ok=True)
 with out.open('w') as log:
  try:rc=subprocess.run(['Singular','-q',str(script)],stdout=log,stderr=subprocess.STDOUT,timeout=seconds,preexec_fn=limit).returncode
  except subprocess.TimeoutExpired:rc=124
 print('LIFT',source,'returncode',rc,'seconds',time.time()-start,flush=True)
 if rc or 'LIFT_DONE' not in out.read_text():sys.exit(1)
acc=C.constant(0);terms=0
for i,e in enumerate(eqs,1):
 p=Path(str(stem)+f'_h{i}.txt');gz=Path(str(p)+'.gz')
 s=p.read_text().strip() if p.exists() else gzip.decompress(gz.read_bytes()).decode().strip()
 h=fmpq_mpoly(s,C);acc+=h*fmpq_mpoly(e,C);terms+=len(h)
 gz.write_bytes(gzip.compress(s.encode(),mtime=0));p.unlink(missing_ok=True)
assert acc.is_one(),str(acc)
result=dict(source=str(source),verified=True,identity='sum_i h_i*f_i=1',arithmetic='python-flint fmpq_mpoly',terms=terms,seconds=time.time()-start)
stem.with_suffix('.certificate.json').write_text(json.dumps(result,indent=2));print('EXACT_Q_UNIT_IDEAL_PASS',result,flush=True)
