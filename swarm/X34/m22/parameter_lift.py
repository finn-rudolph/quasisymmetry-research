"""Exact lift over Q(k3v0), then independently clear/verify denominators."""
import sys,json,time,resource,subprocess,gzip
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
D=json.loads(Path('swarm/X34/m22/h_nonzero.json').read_text());names=D['active'];u=names[0];polyvars=names[1:][::-1];tag=sys.argv[1] if len(sys.argv)>1 else 'parameter';sec=int(sys.argv[2]) if len(sys.argv)>2 else 60
if '--reverse' in sys.argv:polyvars=polyvars[::-1]
stem=Path('swarm/X34/m22')/tag;eqs=D['equations'];C=fmpq_mpoly_ctx.get(names,ordering='degrevlex')
script=stem.with_suffix('.sing');log=stem.with_suffix('.txt');status=stem.with_suffix('.status.json')
body='ring r=(0,'+u+'),('+','.join(polyvars)+'),dp;\nshort=0;\nideal I='+',\n'.join(eqs)+';\nmatrix T=lift(I,ideal(1));\nint i;poly p;string line;\nfor(i=1;i<=nrows(T);i++){p=T[i,1];while(p!=0){line=string(numerator(leadcoef(p)))+"|"+string(denominator(leadcoef(p)))+"|"+string(leadmonom(p));write("'+str(stem)+'_"+string(i)+".terms.txt",line);p=p-lead(p);}}\nprint("PARAMETER_LIFT_DONE");quit;\n'
script.write_text(body)
if "--export-only" in sys.argv:print("EXPORTED",script,flush=True);sys.exit(0)
def limits():resource.setrlimit(resource.RLIMIT_FSIZE,(1900000,1900000))
start=time.time()
if '--verify-only' not in sys.argv:
 for i in range(1,len(eqs)+1):Path(str(stem)+f'_{i}.terms.txt').unlink(missing_ok=True)
 with log.open('w') as out:
  try:rc=subprocess.run(['Singular','-q',str(script)],stdout=out,stderr=subprocess.STDOUT,timeout=sec,preexec_fn=limits).returncode
  except subprocess.TimeoutExpired:rc=124
 status.write_text(json.dumps(dict(returncode=rc,seconds=time.time()-start),indent=2))
 print('PARAMETER_LIFT',tag,rc,time.time()-start,flush=True)
 if rc or 'PARAMETER_LIFT_DONE' not in log.read_text():sys.exit(1)
parsed=[];denom=C.constant(1)
for i in range(1,len(eqs)+1):
 f=Path(str(stem)+f'_{i}.terms.txt');rows=[]
 for line in f.read_text().splitlines() if f.exists() else []:
  a,b,m=line.split('|');N=fmpq_mpoly(a.replace('(','').replace(')',''),C);B=fmpq_mpoly(b.replace('(','').replace(')',''),C);M=fmpq_mpoly(m,C)
  assert B and all(not d for d in B.degrees()[1:]);denom=denom*B/denom.gcd(B);rows.append((N,B,M))
 parsed.append(rows)
nums=[];acc=C.constant(0)
for i,(rows,e) in enumerate(zip(parsed,eqs),1):
 h=sum((N*(denom/B)*M for N,B,M in rows),C.constant(0));nums.append(h);acc+=h*fmpq_mpoly(e,C)
 out=Path(str(stem)+f'_h{i}.txt.gz');out.write_bytes(gzip.compress(str(h).encode(),mtime=0))
assert acc==denom,(len(acc),len(denom))
result=dict(model='swarm/X34/m22/h_nonzero.json',parameter=u,polyvars=polyvars,target=str(denom),verified=True,identity='sum_i h_i*f_i=D(k3v0)',terms=sum(map(len,nums)),denominator_factors=[(str(f),int(e)) for f,e in denom.factor()[1]],seconds=time.time()-start)
stem.with_suffix('.certificate.json').write_text(json.dumps(result,indent=2));print('EXACT_PARAMETER_IDENTITY_PASS',result,flush=True)
