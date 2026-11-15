"""Ask Singular for, then independently verify, an exact unit-ideal witness."""
import argparse,json,subprocess,time,resource,gzip
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
ap=argparse.ArgumentParser();ap.add_argument('model');ap.add_argument('--seconds',type=int,default=90);ap.add_argument('--verify-only',action='store_true');args=ap.parse_args()
d=json.loads(Path(args.model).read_text());assert not d.get('prime',0)
names=d['variables'][::-1];eqs=d['equations'];stem=str(Path(args.model).with_suffix(''))+'_bezout'
src=stem+'.sing'
body='ring r=0,('+','.join(names)+'),dp;\nideal I='+',\n'.join(eqs)+';\n'
body+='matrix T=lift(I,ideal(1));\nprint("LIFT_RETURNED");\n'
body+=f'int i;for(i=1;i<=nrows(T);i++){{write("{stem}_"+string(i)+".txt",string(T[i,1]));}}\nquit;\n'
def limits():resource.setrlimit(resource.RLIMIT_FSIZE,(1900000,1900000))
ts=time.time()
if not args.verify_only:
    Path(src).write_text(body)
    for i in range(1,len(eqs)+1):Path(f'{stem}_{i}.txt').unlink(missing_ok=True)
    with open(stem+'.txt','w') as log:
        try:rc=subprocess.run(['Singular','-q',src],stdout=log,stderr=subprocess.STDOUT,timeout=args.seconds,preexec_fn=limits).returncode
        except subprocess.TimeoutExpired:rc=124
    print('Singular lift',rc,'seconds',time.time()-ts,flush=True)
    assert rc==0,Path(stem+'.txt').read_text()[-1000:]
C=fmpq_mpoly_ctx.get(names,ordering='degrevlex');summ=C.constant(0);nn=0
for i,e in enumerate(eqs,1):
    path=Path(f'{stem}_{i}.txt');gz=Path(str(path)+'.gz')
    value=path.read_text().strip() if path.exists() else gzip.decompress(gz.read_bytes()).decode().strip()
    coeff=fmpq_mpoly(value,C)
    summ+=coeff*fmpq_mpoly(e,C);nn+=len(coeff)
    gz.write_bytes(gzip.compress(value.encode(),mtime=0));path.unlink(missing_ok=True)
assert summ.is_one(),str(summ)
result=dict(model=args.model,identity='sum_i h_i*f_i=1',verified=True,arithmetic='independent python-flint fmpq_mpoly',terms=nn,seconds=time.time()-ts)
Path(stem+'.json').write_text(json.dumps(result,indent=2));print(result,flush=True)
