"""Run local algebra tools with bounded resources and reproducible inputs."""
import argparse,json,subprocess,time
from pathlib import Path

ap=argparse.ArgumentParser();ap.add_argument('model');ap.add_argument('--prime',type=int,default=32003)
ap.add_argument('--seconds',type=int,default=90);ap.add_argument('--tool',choices=['msolve','Singular'],default='msolve')
ap.add_argument('--slice',type=int,default=0);ap.add_argument('--saturate',action='store_true');args=ap.parse_args()
d=json.loads(Path(args.model).read_text());stem=Path(args.model).with_suffix('')
tag=f'{stem}_{args.tool}_p{args.prime}_slice{args.slice}'+('_sat' if args.saturate else '')
names=d['variables'][::-1];eqs=d.get('equations',[]).copy()
for fname in d.get('equation_files',[]):eqs+=json.loads(Path(fname).read_text())
assert d.get('prime',0) in (0,args.prime),'cannot change characteristic of modular coefficients'
if args.saturate:
    names=['sat']+names;eqs.append('sat*('+d['ranktwo']+')-1')
# Deterministic affine slices are diagnostics only, never a global exclusion.
for i in range(args.slice):eqs.append(f'{names[-1-i]}-({i+2})')
if args.tool=='msolve':
    src=tag+'.ms';Path(src).write_text(','.join(names)+'\n'+str(args.prime)+'\n'+',\n'.join(eqs)+'\n')
    cmd=['msolve','-f',src,'-o',tag+'.answer.txt','-t','8','-v','2','-g','1']
else:
    src=tag+'.sing';Path(src).write_text('ring r='+str(args.prime)+',('+','.join(names)+'),dp;\nideal I='+',\n'.join(eqs)+';\noption(redSB);\nideal G=std(I);\nprint("DIM");dim(G);\nprint("BASIS");G;\nquit;\n')
    cmd=['Singular','-q',src]
ts=time.time();print('RUN',cmd,'timeout',args.seconds,flush=True)
with open(tag+'.txt','w') as log:
    try:r=subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT,timeout=args.seconds);rc=r.returncode
    except subprocess.TimeoutExpired:rc=124
print('DONE',rc,'seconds',time.time()-ts,flush=True)
Path(tag+'.status.json').write_text(json.dumps(dict(command=cmd,returncode=rc,seconds=time.time()-ts),indent=2))
print(Path(tag+'.txt').read_text()[-5000:])
