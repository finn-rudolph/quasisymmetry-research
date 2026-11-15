"""Bounded sequential two-prime sweep; every Python child uses swarm/sw.

The summary records timeouts as undecided, never as nonunit ideals.
"""
import argparse,json,os,subprocess,time,random
from fractions import Fraction
from pathlib import Path

BASE=Path('swarm/X29/runs')
CASES={
    'g1':'2,1,1,1,2',
    'g2':'1,2,1,-1,3',
    'g3':'-1,1,2,2,1',
    'g4':'3,2,1,1,-2',
    'h0_1':'1,0,1,1,1',
    'h0_2':'2,0,1,1,2',
    'a0_1':'0,1,1,2,1',
    'a0_2':'0,2,1,1,2',
    'a0_g0':'0,1,1,1,1',
    's0_1':'1,1,1,1,-1',
    's0_2':'2,1,1,2,-2',
    's0_exact':'1,0,1,1,-1',
}
_rng=random.Random(29)
for _i in range(1,7):
    while True:
        _v=[Fraction(_rng.choice([-3,-2,-1,1,2,3]),_rng.choice([1,1,2])) for _ in range(5)]
        if _v[3]+_v[4]:break
    CASES['random'+str(_i)]=','.join(map(str,_v))

def run(cmd,log,seconds):
    env=dict(os.environ,SW_TIMEOUT=str(seconds),SW_MEM_GB='4')
    start=time.time()
    with open(log,'w') as f:
        try:
            p=subprocess.run(['swarm/sw','run','X29']+cmd,stdout=f,
                             stderr=subprocess.STDOUT,env=env,timeout=seconds+15)
            rc=p.returncode
        except subprocess.TimeoutExpired:
            rc=124
    return rc,round(time.time()-start,3)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--cases',default='g1,g2,h0_1,a0_1,s0_1')
    ap.add_argument('--primes',default='32003,32009')
    ap.add_argument('--model-seconds',type=int,default=240)
    ap.add_argument('--solve-seconds',type=int,default=180)
    ap.add_argument('--tag',default='sweep')
    args=ap.parse_args();BASE.mkdir(exist_ok=True)
    summary=BASE/(args.tag+'.json')
    records=json.loads(summary.read_text()) if summary.exists() else []
    for case in args.cases.split(','):
        pars=CASES[case]
        for p in map(int,args.primes.split(',')):
            if any(r['case']==case and r['prime']==p for r in records):continue
            tag=f'{case}_p{p}';model=BASE/(tag+'_L11.json')
            record=dict(case=case,pars=pars,prime=p,result='undecided')
            print('BEGIN',case,pars,p,flush=True)
            rc,sec=run(['swarm/X29/inv_model.py','--stage','11',f'--pars={pars}',
                        '--prime',str(p),'--localize-rank','--span',
                        '--stop-terms','1500000','--tag',tag],
                       BASE/(tag+'_build.txt'),args.model_seconds)
            record.update(model_rc=rc,model_seconds=sec,model=str(model))
            if rc==0 and model.exists():
                d=json.loads(model.read_text());record.update(variables=len(d['variables']),stats=d['stats'][-1])
                rc,sec=run(['swarm/X29/solve_slice.py',str(model),'--prime',str(p),
                           '--seconds',str(args.solve_seconds),'--tool','msolve'],
                          BASE/(tag+'_solve.txt'),args.solve_seconds+15)
                status=model.with_suffix('').as_posix()+f'_msolve_p{p}_slice0.status.json'
                answer=model.with_suffix('').as_posix()+f'_msolve_p{p}_slice0.answer.txt'
                record.update(solve_wrapper_rc=rc,solve_seconds=sec)
                if Path(status).exists():record['solver']=json.loads(Path(status).read_text())
                if Path(answer).exists():
                    ans=Path(answer).read_text();record['answer']=answer
                    if record.get('solver',{}).get('returncode')==0:
                        record['result']='unit' if '[1]:' in ans or ans.strip()=='[1]' else 'nonunit'
            records.append(record);summary.write_text(json.dumps(records,indent=2))
            print('RESULT',json.dumps(record),flush=True)

if __name__=='__main__':main()
