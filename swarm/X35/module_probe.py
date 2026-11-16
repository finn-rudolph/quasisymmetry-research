"""Export/probe the audited pressure module; launch only through sw run X35.

No solver report is a Q certificate. A saved exact matrix multiplier would
be required before using membership in a proof. All outputs stay in X35.
"""
import argparse, gzip, hashlib, json, resource, subprocess, time
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq_mpoly, fmpz_mod_mpoly_ctx

ap=argparse.ArgumentParser()
ap.add_argument('--prime',type=int,default=32003)
ap.add_argument('--seconds',type=int,default=60)
ap.add_argument('--power',type=int,default=8)
ap.add_argument('--parameter-y',action='store_true')
ap.add_argument('--saturate',action='store_true')
ap.add_argument('--toric',action='store_true')
ap.add_argument('--export-only',action='store_true')
ap.add_argument('--prefix',required=True)
a=ap.parse_args()
base=Path(a.prefix)
assert base.is_relative_to(Path('swarm/X35'))
base.parent.mkdir(parents=True,exist_ok=True)
src=Path('swarm/X30/runs/resume_generic_module.json.gz')
d=json.loads(gzip.decompress(src.read_bytes()))
C=fmpq_mpoly_ctx.get(('w','x','y'),ordering='lex')
entries=[[fmpq_mpoly(q,C) for q in row] for row in d['matrix']]
assert len(entries)==15 and all(len(row)==6 for row in entries)
row_scalings=[]
if a.toric:
    # Original x=1/X,h=H/X,p=P/(X^2*y^2); print X as x locally.
    # Scale the six columns by the corresponding monomial denominators,
    # then multiply each row by a power of X*y to clear all Laurent powers.
    sx=[5,3,1,4,2,0]; sy=[4,2,0,4,2,0]
    for i,row in enumerate(entries):
        terms=[{(m[0],-m[1]-sx[j],m[2]-sy[j]):c for m,c in q.to_dict().items()} for j,q in enumerate(row)]
        vx=min((m[1] for dd in terms for m in dd),default=0)
        vy=min((m[2] for dd in terms for m in dd),default=0)
        entries[i]=[C.from_dict({(m[0],m[1]-vx,m[2]-vy):c for m,c in dd.items()}) for dd in terms]
        row_scalings.append([int(-vx),int(-vy)])
if a.prime:
    R=fmpz_mod_mpoly_ctx.get(('w','x','y'),a.prime,ordering='lex')
    def emit(q):
        return str(R.from_dict({m:int(c.p)*pow(int(c.q),-1,a.prime)%a.prime for m,c in q.to_dict().items()}))
else:
    def emit(q):return str(q)
guard=C.constant(1)
if a.toric:
    w,x,y=C.gens()
    guard=x*y*(2*y-1-w)*(2*y-2-w)*(y-1-w)*((y-1)*(3*y-2*w)-x*y)*(y-1-3*w)
else:
    for q in d['guard_factors']:guard*=fmpq_mpoly(q,C)
pars='('+str(a.prime)+',y)' if a.parameter_y else str(a.prime)
names=('w,x' if a.parameter_y else 'w,x,y')
if a.saturate:names='ss,'+names
order=sorted(range(15),key=lambda i:(max(int(q.total_degree()) for q in entries[i]),sum(len(q) for q in entries[i])))
vectors=['['+','.join(emit(q) for q in entries[i])+']' for i in order]
source='ring r='+pars+',('+names+'),(dp,C);\nshort=0;\n'
source+='module M='+',\n'.join(vectors)+';\npoly gg='+emit(guard)+';\n'
if a.saturate:
    source+='module MM=M; int k; vector vv; for(k=1;k<=6;k++){ vv=gen(k); MM=MM,(ss*gg-1)*vv; }\n'
else:source+='module MM=M;\n'
source+='print("MODULE_STD_BEGIN");\nmodule G=std(MM);\nprint("MODULE_STD_END "+string(size(G)));\n'
source+='vector v=[0,0,0,0,0,1]; v=reduce(v,G);\nint j;\n'
source+='if(v==0){print("MEMBERSHIP_POWER_0");}\n'
if not a.saturate:
    source+='for(j=1;j<='+str(a.power)+';j++){v=reduce(gg*v,G); if(v==0){print("MEMBERSHIP_POWER_"+string(j));break;} print("REMAINDER_POWER_"+string(j)+" size="+string(size(v)));}\n'
source+='print("MODULE_PROBE_COMPLETE");\nquit;\n'
assert len(source.encode())<1900000
base.with_suffix('.sing').write_text(source)
meta={'source':str(src),'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'prime':a.prime,'parameter_y':a.parameter_y,'saturate':a.saturate,'toric':a.toric,'toric_row_scalings':row_scalings,'generator_order':order,'script_bytes':len(source),'verified_identity':False}
if a.export_only:
    meta['export_only']=True
else:
    def limits():
        resource.setrlimit(resource.RLIMIT_FSIZE,(1900000,1900000))
        resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    t=time.monotonic()
    with base.with_suffix('.txt').open('w') as out:
        try:
            rc=subprocess.run(['Singular','-q',str(base.with_suffix('.sing'))],stdout=out,stderr=subprocess.STDOUT,timeout=a.seconds,preexec_fn=limits).returncode
        except subprocess.TimeoutExpired:rc=124
    output=base.with_suffix('.txt').read_text()
    meta.update(rc=rc,seconds=time.monotonic()-t,completed='MODULE_PROBE_COMPLETE' in output,membership_lines=[s for s in output.splitlines() if s.startswith('MEMBERSHIP_')])
base.with_suffix('.status.json').write_text(json.dumps(meta,indent=2)+'\n')
print(json.dumps(meta,indent=2),flush=True)
