"""Rank-two (H-affine) module certificate route, without pressure reduction.
Use only via sw run X35. --export-only launches no Singular process.
"""
import argparse,gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly,fmpz_mod_mpoly_ctx
ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=32003);ap.add_argument('--seconds',type=int,default=60);ap.add_argument('--power',type=int,default=8);ap.add_argument('--lift',action='store_true');ap.add_argument('--export-only',action='store_true');ap.add_argument('--prefix',required=True);ap.add_argument('--source',default='swarm/X35/toric_generic_Q.ms');a=ap.parse_args();base=Path(a.prefix);assert base.is_relative_to(Path('swarm/X35'));base.parent.mkdir(parents=True,exist_ok=True)
source=Path(a.source);lines=source.read_text().splitlines();assert lines[0]=='sat,H,P,W,X,Y' and lines[1]=='0';texts=[s.strip() for s in '\n'.join(lines[2:]).split(',')];O=fmpq_mpoly_ctx.get(('sat','H','P','W','X','Y'),ordering='lex');C=fmpq_mpoly_ctx.get(('P','W','X','Y'),ordering='lex');P,W,X,Y=C.gens();old=[fmpq_mpoly(t,O) for t in texts];assert len(old)==7;matrix=[]
def part(f,k):return C.from_dict({m[2:]:c for m,c in f.to_dict().items() if m[1]==k})
F=part(old[0],0);assert old[0].degrees()[0]==old[0].degrees()[1]==0
for f in old[1:6]:
 assert f.degrees()[0]==0 and f.degrees()[1]<=1
 matrix.append([part(f,1),part(f,0)])
matrix.extend([[F,C.constant(0)],[C.constant(0),F]])
g=X*Y*(2*Y-1-W)*(2*Y-2-W)*(Y-1-W)*((Y-1)*(3*Y-2*W)-X*Y)
if a.prime:
 R=fmpz_mod_mpoly_ctx.get(('P','W','X','Y'),a.prime,ordering='lex')
 def emit(f):return str(R.from_dict({m:int(c.p)*pow(int(c.q),-1,a.prime)%a.prime for m,c in f.to_dict().items()}))
else:
 def emit(f):return str(f)
script='ring r='+str(a.prime)+',(P,W,X,Y),(dp,C);\nshort=0;\nmodule M='+',\n'.join('['+','.join(emit(f) for f in row)+']' for row in matrix)+';\npoly gg='+emit(g)+';\n'
script+='print("RANK2_STD_BEGIN");\n'
script+=('matrix TT; module K=liftstd(M,TT);\n' if a.lift else 'module K=std(M);\n')
script+='print("RANK2_STD_END "+string(size(K)));\nvector target=[0,1]; vector v=reduce(target,K); int k=0; int found=0;\nif(v==0){found=1;}\n'
script+='while(found==0 && k<'+str(a.power)+'){k++; target=gg*target; v=reduce(gg*v,K); if(v==0){found=1;} print("RANK2_POWER_"+string(k)+" size="+string(size(v)));}\n'
script+='if(found==1){print("RANK2_MEMBERSHIP_POWER_"+string(k));\n'
if a.lift:
 script+='matrix qlift=lift(K,module(target)); matrix certmat=TT*qlift; matrix checkmat=M*certmat; if(checkmat[1,1]!=target[1] || checkmat[2,1]!=target[2]){ERROR("representation verification failed");} else {\n'
 for i in range(7):script+='write(":w '+str(base)+'.coef'+str(i)+'.txt",string(certmat['+str(i+1)+',1]));\n'
 script+='write(":w '+str(base)+'.power.txt",string(k)); print("RANK2_CERTIFICATE_WRITTEN");}\n'
script+='}\nprint("RANK2_COMPLETE");\nquit;\n';assert len(script)<1900000;base.with_suffix('.sing').write_text(script)
record={'source':str(source),'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'prime':a.prime,'guard':str(g),'generators':[[str(f) for f in row] for row in matrix],'target':'G^k*e2','lift':a.lift,'max_power':a.power,'verified_Q_identity':False,'evidence':'exact source module export; no membership claim'}
base.with_suffix('.sources.json.gz').write_bytes(gzip.compress(json.dumps(record).encode(),mtime=0))
if not a.export_only:
 def limits():resource.setrlimit(resource.RLIMIT_FSIZE,(1900000,1900000));resource.setrlimit(resource.RLIMIT_CORE,(0,0))
 t=time.monotonic()
 with base.with_suffix('.txt').open('w') as out:
  try:rc=subprocess.run(['Singular','-q',str(base.with_suffix('.sing'))],stdout=out,stderr=subprocess.STDOUT,timeout=a.seconds,preexec_fn=limits).returncode
  except subprocess.TimeoutExpired:rc=124
 result=base.with_suffix('.txt').read_text();record.update(rc=rc,seconds=time.monotonic()-t,completed='RANK2_COMPLETE' in result,membership_lines=[s for s in result.splitlines() if s.startswith('RANK2_MEMBERSHIP')],certificate_written='RANK2_CERTIFICATE_WRITTEN' in result)
else:record['export_only']=True
record.pop('generators');base.with_suffix('.status.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2),flush=True)
