"""Bounded exact-Q bivariate guard-power membership certificate.

Run only through sw X30. Any successful identity is independently
multiplied with FLINT before it is labelled verified.
"""
import argparse,gzip,json,math,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly,fmpq_mpoly_ctx
ap=argparse.ArgumentParser();ap.add_argument('--seconds',type=int,default=10)
ap.add_argument('--prefix',default='swarm/X30/runs/resume_generic_E0_guard_power')
a=ap.parse_args();t=time.time();base=Path(a.prefix)
assert base.is_relative_to(Path('swarm/X30'))
d=json.loads(gzip.decompress(Path('swarm/X30/runs/resume_generic_E0module.json.gz').read_bytes()))
C=fmpq_mpoly_ctx.get(('x','y'),ordering='lex')
fs=[fmpq_mpoly(v['poly'],C) for v in d['minors']]
guard=C.constant(1)
for v in d['guards']:guard*=fmpq_mpoly(v,C)
source=base.with_suffix('.sing');output=base.with_suffix('.txt')
source.write_text('ring r=0,(x,y),dp;\nshort=0;\nideal I='+','.join(map(str,fs))+';\n'
 'poly g='+str(guard)+';\nmatrix T; ideal G=liftstd(I,T);\n'
 'print("BASIS_COMPLETED");\nint n; int j; poly H; matrix U; matrix V;\n'
 'for(n=1;n<=16;n=n*2){H=g^n;\n'
 'if(reduce(H,G)==0){U=lift(G,ideal(H));V=T*U;\n'
 'print("GUARD_CERTIFICATE_BEGIN");print("POWER_BEGIN");print(n);print("POWER_END");\n'
 'for(j=1;j<=size(I);j++){print("MULTIPLIER_BEGIN_"+string(j));print(V[j,1]);print("MULTIPLIER_END");}\n'
 'print("GUARD_CERTIFICATE_END");break;}\n}\nquit;\n')
def limits():
    resource.setrlimit(resource.RLIMIT_FSIZE,(1900000,1900000))
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
with output.open('w') as fp:
    try:
        rc=subprocess.run(['Singular','-q',str(source)],stdout=fp,stderr=subprocess.STDOUT,
                          timeout=a.seconds,preexec_fn=limits).returncode
    except subprocess.TimeoutExpired:rc=124
rec={'source':'resume_generic_E0module.json.gz','rc':rc,'seconds':time.time()-t,
     'verified_identity':False,'guard_factors':d['guards']}
txt=output.read_text()
if rc==0 and 'GUARD_CERTIFICATE_END' in txt:
    power=int(txt.split('POWER_BEGIN\n',1)[1].split('POWER_END',1)[0].strip())
    hs=[]
    for i in range(1,len(fs)+1):
        s=txt.split('MULTIPLIER_BEGIN_'+str(i)+'\n',1)[1].split('MULTIPLIER_END',1)[0]
        hs.append(fmpq_mpoly(''.join(s.splitlines()).strip(),C))
    assert sum((f*h for f,h in zip(fs,hs)),C.constant(0))==guard**power
    rec.update(verified_identity=True,power=power,multipliers=len(fs),
               evidence='exact rational guard-power ideal membership, independently multiplied by FLINT')
base.with_suffix('.status.json').write_text(json.dumps(rec,indent=2));print(rec,flush=True)
