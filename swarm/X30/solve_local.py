"""Bounded local algebra runner. Run only through swarm/sw run X30."""
import argparse,json,os,resource,subprocess,time
from pathlib import Path
ap=argparse.ArgumentParser();ap.add_argument('source');ap.add_argument('--prime',type=int,default=32003)
ap.add_argument('--seconds',type=int,default=120);ap.add_argument('--prefix',required=True)
ap.add_argument('--tool',choices=['msolve','std','slimgb'],default='msolve')
ap.add_argument('--pairs',type=int,default=0);ap.add_argument('--extra',action='append',default=[])
ap.add_argument('--gb',type=int,choices=[1,2],default=1)
a=ap.parse_args();assert 0<a.seconds<=10800;assert Path(a.prefix).is_relative_to(Path('swarm/X30'))
src=Path(a.source).read_text().splitlines();names=src[0].strip();oldprime=int(src[1]);assert oldprime in (0,a.prime)
polys='\n'.join(src[2:]).strip().rstrip(',')
assert '(' not in polys and ')' not in polys,'msolve inputs must be expanded'
if a.extra:
 import sympy as s
 local={v:s.Symbol(v) for v in names.split(',')}
 polys+=',\n'+',\n'.join(str(s.expand(s.sympify(f,locals=local))).replace('**','^') for f in a.extra)
base=Path(a.prefix);os.environ['TMPDIR']=str(Path('swarm/X30/runs').resolve())
if a.tool=='msolve':
 source=Path(a.prefix+'.ms');source.write_text(names+'\n'+str(a.prime)+'\n'+polys+'\n')
 cmd=['msolve','-f',str(source),'-o',a.prefix+'.answer.txt','-t','6','-v','2','-g',str(a.gb)]
 if a.pairs:cmd+=['-m',str(a.pairs)]
else:
 source=Path(a.prefix+'.sing')
 source.write_text('ring r=%d,(%s),dp;\nideal I=\n'%(a.prime,names)+polys+';\noption(redSB);\nideal G='+a.tool+'(I);\nprint("BASIS_DONE");size(G);\nG;\nquit;\n')
 cmd=['Singular','-q',str(source)]
assert source.stat().st_size<2000000
def limits():
 resource.setrlimit(resource.RLIMIT_FSIZE,(1900000,1900000))
 resource.setrlimit(resource.RLIMIT_CORE,(0,0))
start=time.time();print('RUN',cmd,'timeout',a.seconds,flush=True)
with open(a.prefix+'.txt','w') as out:
 try:rc=subprocess.run(cmd,stdout=out,stderr=subprocess.STDOUT,timeout=a.seconds,preexec_fn=limits).returncode
 except subprocess.TimeoutExpired:rc=124
record={'source':a.source,'prime':a.prime,'command':cmd,'rc':rc,'seconds':time.time()-start,'extra':a.extra}
Path(a.prefix+'.status.json').write_text(json.dumps(record,indent=2));print(record,flush=True)
if rc==0:
 ans=Path(a.prefix+'.answer.txt')
 if ans.exists():print('answer_tail',ans.read_text()[-1500:],flush=True)
 else:print('output_tail',Path(a.prefix+'.txt').read_text()[-1500:],flush=True)
