"""Build each rational slice once, then reduce/solve at both primes."""
import argparse,json
from pathlib import Path
from sweep import CASES,BASE,run

CASES.update(g_simple='1,-1,1,0,2',a0_3='0,1,1,2,3',a0_4='0,2,1,3,1')

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--cases',default='random1,random2,random3,random4,random5,random6')
    ap.add_argument('--primes',default='32003,32009')
    ap.add_argument('--model-seconds',type=int,default=240)
    ap.add_argument('--solve-seconds',type=int,default=180)
    ap.add_argument('--tag',default='sweep_q')
    args=ap.parse_args();BASE.mkdir(exist_ok=True)
    summary=BASE/(args.tag+'.json')
    records=json.loads(summary.read_text()) if summary.exists() else []
    for case in args.cases.split(','):
        pars=CASES[case];tag=case+'_Q';model=BASE/(tag+'_L11.json')
        print('BUILD',case,pars,flush=True)
        if not model.exists():
            rc,sec=run(['swarm/X29/inv_model.py','--stage','11',f'--pars={pars}',
                       '--prime','0','--localize-rank','--span','--stop-terms','1500000',
                       '--tag',tag],BASE/(tag+'_build.txt'),args.model_seconds)
        else:rc,sec=0,0
        for p in map(int,args.primes.split(',')):
            if any(r['case']==case and r['prime']==p for r in records):continue
            record=dict(case=case,pars=pars,prime=p,model=str(model),model_rc=rc,
                        model_seconds=sec,result='undecided')
            if rc==0 and model.exists():
                d=json.loads(model.read_text());record.update(variables=len(d['variables']),stats=d['stats'][-1])
                src,ss=run(['swarm/X29/solve_slice.py',str(model),'--prime',str(p),
                           '--seconds',str(args.solve_seconds),'--tool','msolve'],
                          BASE/(tag+f'_solve_p{p}.txt'),args.solve_seconds+15)
                prefix=model.with_suffix('').as_posix()+f'_msolve_p{p}_slice0'
                status=Path(prefix+'.status.json');answer=Path(prefix+'.answer.txt')
                record.update(solve_wrapper_rc=src,solve_seconds=ss)
                if status.exists():record['solver']=json.loads(status.read_text())
                if answer.exists():
                    ans=answer.read_text();record['answer']=str(answer)
                    if record.get('solver',{}).get('returncode')==0:
                        record['result']='unit' if '[1]:' in ans or ans.strip()=='[1]' else 'nonunit'
            records.append(record);summary.write_text(json.dumps(records,indent=2))
            print('RESULT',json.dumps(record),flush=True)

if __name__=='__main__':main()
