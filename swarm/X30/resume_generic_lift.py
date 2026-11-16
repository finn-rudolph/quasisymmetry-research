"""Bounded exact-Q Singular lift with FLINT identity verification. Via sw only."""
import argparse,json,os,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly,fmpq_mpoly_ctx
ap=argparse.ArgumentParser();ap.add_argument('source');ap.add_argument('--prefix',required=True)
ap.add_argument('--seconds',type=int,default=30);a=ap.parse_args();t=time.time()
base=Path(a.prefix);assert base.is_relative_to(Path('swarm/X30'))
src=Path(a.source).read_text().splitlines();names=src[0];assert int(src[1])==0
polys='\n'.join(src[2:]).strip().rstrip(',');assert '(' not in polys and ')' not in polys
source=base.with_suffix('.sing');output=base.with_suffix('.txt')
source.write_text('ring r=0,('+names+'),dp;\nshort=0;\nideal I='+polys+';\n'
 'matrix T;\nideal G=liftstd(I,T);\n'
 'if(size(G)==1 && G[1]==1){\nprint("UNIT_CERTIFICATE_BEGIN");\n'
 'int i;for(i=1;i<=size(I);i++){print("MULTIPLIER_BEGIN_"+string(i));print(T[i,1]);print("MULTIPLIER_END");}\n'
 'print("UNIT_CERTIFICATE_END");}\nelse{print("NONUNIT_OR_UNFINISHED_CERTIFICATE");size(G);}\nquit;\n')
def limits():
    resource.setrlimit(resource.RLIMIT_FSIZE,(1900000,1900000));resource.setrlimit(resource.RLIMIT_CORE,(0,0))
with output.open('w') as fp:
    try:rc=subprocess.run(['Singular','-q',str(source)],stdout=fp,stderr=subprocess.STDOUT,
                          timeout=a.seconds,preexec_fn=limits).returncode
    except subprocess.TimeoutExpired:rc=124
record={'source':a.source,'rc':rc,'seconds':time.time()-t,'verified_identity':False}
text=output.read_text()
if rc==0 and 'UNIT_CERTIFICATE_END' in text:
    C=fmpq_mpoly_ctx.get(tuple(names.split(',')),ordering='lex')
    inputs=[fmpq_mpoly(s.strip().replace('\n',''),C) for s in polys.split(',')]
    multipliers=[]
    for i in range(1,len(inputs)+1):
        begin='MULTIPLIER_BEGIN_'+str(i)+'\n'
        part=text.split(begin,1)[1].split('MULTIPLIER_END',1)[0].strip()
        multipliers.append(fmpq_mpoly(''.join(part.splitlines()),C))
    result=sum((f*g for f,g in zip(inputs,multipliers)),C.constant(0));assert result==1
    record.update(verified_identity=True,multipliers=len(inputs),evidence='exact rational Bezout identity rechecked in FLINT')
base.with_suffix('.status.json').write_text(json.dumps(record,indent=2));print(record,flush=True)
