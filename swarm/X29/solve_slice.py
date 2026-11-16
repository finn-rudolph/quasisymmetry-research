"""Run local algebra tools with bounded resources and reproducible inputs."""
import argparse,json,subprocess,time,os,resource,sys,hashlib
from pathlib import Path
sys.path.insert(0,'swarm/X13')
from artifacts import read_json,equations

ap=argparse.ArgumentParser();ap.add_argument('model');ap.add_argument('--prime',type=int,default=32003)
ap.add_argument('--seconds',type=int,default=90);ap.add_argument('--tool',choices=['msolve','Singular'],default='msolve')
ap.add_argument('--slice',type=int,default=0);ap.add_argument('--saturate',action='store_true')
ap.add_argument('--engine',choices=['std','slimgb'],default='std');ap.add_argument('--pairs',type=int,default=0)
ap.add_argument('--label',default='');args=ap.parse_args()
d=read_json(args.model);stem=Path(args.model).with_suffix('')
assert str(stem).startswith('swarm/X29/'), 'All output must stay in X29'
tag=f'{stem}_{args.tool}_p{args.prime}_slice{args.slice}'+('_sat' if args.saturate else '')
if args.engine!='std':tag+='_'+args.engine
if args.pairs:tag+='_pairs'+str(args.pairs)
if args.label:tag+='_'+args.label
names=d['variables'][::-1];eqs=equations(d)
assert d.get('prime',0) in (0,args.prime),'cannot change characteristic of modular coefficients'
if args.prime:
    # Canonicalize every modular input, including already modular models.
    # Never rely on the solver to parse large integers or fractions.
    from flint import fmpq_mpoly, fmpq_mpoly_ctx, nmod_mpoly_ctx
    CQ=fmpq_mpoly_ctx.get(names,ordering='degrevlex')
    CP=nmod_mpoly_ctx.get(names,args.prime,ordering='degrevlex')
    reduced=[]
    for eq in eqs:
        data={}
        for m,c in fmpq_mpoly(eq,CQ).to_dict().items():
            data[m]=int(c.numerator)*pow(int(c.denominator),-1,args.prime)%args.prime
        reduced.append(str(CP.from_dict(data)))
    eqs=reduced
if args.saturate:
    names=['sat']+names;eqs.append('sat*('+d['ranktwo']+')-1')
# Deterministic affine slices are diagnostics only, never a global exclusion.
for i in range(args.slice):eqs.append(f'{names[-1-i]}-({i+2})')
if args.tool=='msolve':
    src=tag+'.ms';source_text=','.join(names)+'\n'+str(args.prime)+'\n'+',\n'.join(eqs)+'\n'
    cmd=['msolve','-f',src,'-o',tag+'.answer.txt','-t','4','-v','2','-g','1']
    if args.pairs:cmd+=['-m',str(args.pairs)]
else:
    src=tag+'.sing';source_text='ring r='+str(args.prime)+',('+','.join(names)+'),dp;\nideal I='+',\n'.join(eqs)+';\noption(redSB);\nideal G='+args.engine+'(I);\nprint("DIM");dim(G);\nprint("BASIS");G;\nquit;\n'
    cmd=['Singular','-q',src]
fds=()
if len(source_text)<1700000:Path(src).write_text(source_text)
else:
    # Keep every disk artifact below 2MB. The model is already split into
    # small JSON chunks; the external solver reads a seekable memory file.
    fd=os.memfd_create('X13_algebra_input');os.write(fd,source_text.encode());os.lseek(fd,0,0)
    cmd=[f'/proc/self/fd/{fd}' if s==src else s for s in cmd];fds=(fd,)
def output_limit():
    resource.setrlimit(resource.RLIMIT_FSIZE,(1900000,1900000))
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
ts=time.time();print('RUN',cmd,'timeout',args.seconds,flush=True)
with open(tag+'.txt','w') as log:
    try:r=subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT,timeout=args.seconds,pass_fds=fds,preexec_fn=output_limit);rc=r.returncode
    except subprocess.TimeoutExpired:rc=124
print('DONE',rc,'seconds',time.time()-ts,flush=True)
for fd in fds:os.close(fd)
Path(tag+'.status.json').write_text(json.dumps(dict(command=cmd,returncode=rc,seconds=time.time()-ts,
    model=args.model,model_characteristic=d.get('prime',0),solver_characteristic=args.prime,
    modular_coefficients_reduced_explicitly=bool(args.prime),
    solver_input_sha256=hashlib.sha256(source_text.encode()).hexdigest(),
    solver_input_bytes=len(source_text.encode())),indent=2))
print(Path(tag+'.txt').read_text()[-5000:])
