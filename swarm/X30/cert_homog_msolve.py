"""Export homogeneous conic problem; msolve discovery with bounded chunks."""
import argparse,json,pathlib,subprocess,resource,os,time,gzip,threading
from flint import fmpq_mpoly_ctx,fmpq_mpoly
ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=32003);ap.add_argument('--seconds',type=int,default=60);ap.add_argument('--prepare-only',action='store_true');a=ap.parse_args()
b=pathlib.Path('swarm/X30/runs');d=json.loads((b/'cert_conic.json').read_text());old=d['variables'];names=old+['t'];A=fmpq_mpoly_ctx.get(old,ordering='degrevlex');B=fmpq_mpoly_ctx.get(names,ordering='degrevlex');eqs=[]
for expr in d['equations']:
 f=fmpq_mpoly(expr,A);deg=int(f.total_degree());g=B.from_dict({tuple(map(int,m))+(deg-sum(m),):c for m,c in zip(f.monoms(),f.coeffs())});eqs.append(str(g))
d={'variables':names,'equations':eqs,'source':'cert_conic.json'};(b/'cert_conic_homog.json').write_text(json.dumps(d,indent=2))
stem=b/('cert_conic_homog_p'+str(a.prime));inp=pathlib.Path(str(stem)+'.ms');inp.write_text(','.join(names)+'\n'+str(a.prime)+'\n'+',\n'.join(eqs)+'\n')
if a.prepare_only:print('PREPARED');raise SystemExit
os.environ['TMPDIR']=str(b.resolve());ts=time.time();fifo=pathlib.Path(str(stem)+'.fifo');fifo.unlink(missing_ok=True);os.mkfifo(fifo);keepfd=os.open(fifo,os.O_RDWR|os.O_NONBLOCK);chunks=[]
def reader():
 with fifo.open('rb') as f:
  i=0
  while True:
   raw=f.read(1000000)
   if not raw:break
   path=str(stem)+'.answer_'+str(i)+'.txt.gz';pathlib.Path(path).write_bytes(gzip.compress(raw,compresslevel=5,mtime=0));chunks.append(path);i+=1
thread=threading.Thread(target=reader,daemon=True);thread.start()
def limits():resource.setrlimit(resource.RLIMIT_FSIZE,(1900000,1900000))
with open(str(stem)+'.txt','w') as out:
 try:rc=subprocess.run(['msolve','-f',str(inp),'-o',str(fifo),'-g','2','-v','1','-t','1','-c','0'],stdout=out,stderr=subprocess.STDOUT,timeout=a.seconds,preexec_fn=limits).returncode
 except subprocess.TimeoutExpired:rc=124
os.close(keepfd);thread.join(timeout=5);fifo.unlink(missing_ok=True);status={'rc':rc,'seconds':time.time()-ts,'prime':a.prime,'chunks':chunks};pathlib.Path(str(stem)+'_status.json').write_text(json.dumps(status,indent=2));print(status)
