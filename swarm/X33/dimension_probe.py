"""Small fixed-third-jet dimensions over F_p; no generic-section claim."""
import json,re,resource,subprocess,time
from pathlib import Path
R=Path('swarm/X33/runs');start=time.time();records=[]
def limits():
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    resource.setrlimit(resource.RLIMIT_FSIZE,(1800000,1800000))
for seed in ('slice0_p32003','sliceL0_p32003'):
    for level in (8,9,10):
        path=R/f'{seed}_L{level}.json';d=json.loads(path.read_text())
        assert d['prime']==32003 and int(d['ranktwo'])%32003
        assert 'equations' in d
        stem=R/f'{seed}_L{level}_dimension'
        body='ring r=32003,('+','.join(d['variables'])+'),dp;\n'
        body+='ideal I='+',\n'.join(d['equations'])+';\n'
        body+='ideal G=std(I);print("DIM="+string(dim(G)));print("GB_SIZE="+string(size(G)));\n'
        body+='if(dim(G)==0){print("QUOTIENT_DIM="+string(vdim(G)));}quit;\n'
        Path(str(stem)+'.sing').write_text(body)
        t=time.time()
        with Path(str(stem)+'.txt').open('w') as out:
            try:rc=subprocess.run(['Singular','-q',str(stem)+'.sing'],stdout=out,stderr=subprocess.STDOUT,timeout=30,preexec_fn=limits).returncode
            except subprocess.TimeoutExpired:rc=124
        text=Path(str(stem)+'.txt').read_text();vals={k:int(v) for k,v in re.findall(r'(DIM|GB_SIZE|QUOTIENT_DIM)=(-?\d+)',text)}
        rec={'source':str(path),'prime':32003,'status':rc,'seconds':round(time.time()-t,3),'result':vals,
             'scope':'Only this fixed-third-jet stage projection; not full fixed-second-jet dimension.'}
        records.append(rec);print(json.dumps(rec),flush=True)
        (R/'dimension_probes.json').write_text(json.dumps({'records':records,'seconds':round(time.time()-start,3)},indent=2)+'\n')
