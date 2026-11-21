# Last updated 2026-11-21 18:06 by X38 (Codex)
"""Authorized final conic probe. All invocations through swarm/sw run X38.

Uses the previous exact rational-substitution routines, with explicit jet weights,
CORE10 or the same per-prime stage11 cores used by the plane certificates.
Controls are quick planted systems, not a claim of independent jet export.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import pickle
import subprocess
import sys
import time

sys.path.insert(0,'swarm/X38')
import conic10 as previous
from qslib import msolve

PRIMES=(2147483647,2147483629)
CORE11={2147483647:('swarm/X38/work/core11.pkl','4673274155b817d5ffec29101310dcf8d06cf90e58052a3b2002bef3083e62bd'),
        2147483629:('swarm/X38/work/core11_p2.pkl','da4f8c1ef378c8abe55b3e0eab0711ad8e9f3ae11a97f976850b5aa5a3995059')}

def log(event,**data):
    print(event,json.dumps(data,sort_keys=True),flush=True)

def read_source(stage,P):
    if stage==10:
        lib=previous.m46lib
        assert Path(lib.CACHE).is_file()
        with open(lib.CACHE,'rb') as f:cache=pickle.load(f)
        assert cache['_src_sha256']==lib.CORE_SHA256
        core=lib.load_core('stage10')
        return core,previous.NAMES[:-1],{'source_sha256':lib.CORE_SHA256,'cache_sha256':previous.sha(lib.CACHE),'rows':len(core),'stage':10}
    path,expected=CORE11[P]
    assert previous.sha(path)==expected,('certificate core hash mismatch',path)
    with open(path,'rb') as f:data=pickle.load(f)
    assert data['p']==P and data['params']==['t','u','v']
    assert data['names'][-3:]==data['params']
    names=data['names'][:-3]
    assert names==['s1v','nr2','nr3','ni2','ni3'],names
    assert int(data['meta']['L'])==11
    for guard in data['guards']:
        assert len(guard)==1
        exponent=next(iter(guard))
        assert all(e==0 for e in exponent[:-3]),'jet-dependent pivot guard'
    core=[]
    for row in data['polys']:
        nested={}
        for ex,c in row.items():
            ex=tuple(map(int,ex))
            nested.setdefault(ex[:-3],{})[ex[-3:]]=int(c)
        core.append(nested)
    return core,names,{'core_path':path,'core_sha256':expected,'rows':len(core),'stage':11,
                       'meta':data['meta'],'guard_str':data['guard_str'],'row_stages':data['stages']}

def guard():
    return {(0,0,0,0,0,1):-1008,(0,0,0,0,0,2):18,(0,0,0,0,0,3):1}

def run_case(path,rows,names,P,seconds,linalg=44):
    info=msolve.write_input(path,rows,P,names,guards=[guard()])
    result=msolve.run_msolve(path,output_path=str(path)+'.gb.txt',timeout=seconds,
        mode='g2',threads=1,max_pairs=300,linalg=linalg,verbose=2,log_path=str(path)+'.solver.txt')
    a=result.answer
    log('SOLVER_RESULT',file=str(path),P=P,status=a.status,reason=a.reason,
        seconds=result.seconds,peak_KiB=result.max_rss_kb,returncode=result.returncode,
        timed_out=result.timed_out,input_sha256=info.sha256,
        output_sha256=previous.sha(result.output_path) if Path(result.output_path).exists() else None,
        basis=list(a.basis) if a.ok and len(a.basis)<12 else None,
        command=list(result.command))
    if result.stderr_tail:
        print('SOLVER_TAIL_BEGIN\n'+result.stderr_tail[-3500:]+'\nSOLVER_TAIL_END',flush=True)
    return result,info

def controls(rows,names,weights,P,prefix):
    # Strongly typed prime bounds plus actual near-limit coefficient smoke test.
    assert 2**30<P<msolve.INT32_LIMIT==2**31
    smoke=Path(str(prefix)+'.char.ms')
    info=msolve.write_input(smoke,[{(1,):1,(0,):2}],P,['x'],guards=[{(1,):1}])
    r=msolve.run_msolve(smoke,output_path=str(smoke)+'.gb.txt',timeout=15,mode='g2',
                       threads=1,max_pairs=300,linalg=2,log_path=str(smoke)+'.solver.txt')
    assert r.answer.ok and not r.answer.is_unit and r.answer.char==P and r.answer.vdim()==1
    log('CHARACTERISTIC_ACCEPTED',P=P,limit_exclusive=msolve.INT32_LIMIT,
        basis=list(r.answer.basis),input_sha256=info.sha256,seconds=r.seconds)
    point=(2,3,5,7,11,11)
    shifted=[]
    for row in rows:
        val=0
        for ex,c in row.items():
            assert all(ex[i]%weights[i]==0 for i in range(5))
            term=c
            for i in range(5):term=term*pow(point[i],ex[i]//weights[i],P)%P
            val=(val+term*pow(point[5],ex[5],P))%P
        new=dict(row);zero=(0,)*6
        new[zero]=(new.get(zero,0)-val)%P
        shifted.append({e:c for e,c in new.items() if c})
    # Pin the original jets to a point, retaining the exact Kummer multiplicity.
    for i,w in enumerate(weights+(1,)):
        ex=[0]*6;ex[i]=w
        shifted.append({tuple(ex):1,(0,)*6:-point[i]%P})
    r,info=run_case(Path(str(prefix)+'.plant.ms'),shifted,names,P,30,linalg=2)
    assert r.answer.ok and not r.answer.is_unit
    assert r.answer.char==P and r.answer.vdim()==math.prod(weights)
    log('PLANTED_CONTROL_PASS',P=P,original_point=point,weights=weights,
        expected_vdim=math.prod(weights),actual_vdim=r.answer.vdim(),
        scope='shifted rows plus pinned point: writer, Kummer substitution, guard and parser only')
    # Repeat the planted case with precisely the target's probabilistic backend;
    # compare its entire basis to the deterministic linalg=2 control.
    r44,info44=run_case(Path(str(prefix)+'.plant44.ms'),shifted,names,P,30,linalg=44)
    assert r44.answer.ok and not r44.answer.is_unit
    assert r44.answer.char==P and r44.answer.basis==r.answer.basis
    log('PLANTED_SAME_OPTIONS_PASS',P=P,linalg=44,exact_control_linalg=2,
        identical_full_basis=True,vdim=r44.answer.vdim())

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('prime',type=int,choices=PRIMES)
    ap.add_argument('--stage',type=int,choices=(10,11),default=11)
    ap.add_argument('--weights',default='4,2,6,4,10')
    ap.add_argument('--seconds',type=float,default=1800)
    ap.add_argument('--prefix',required=True)
    ap.add_argument('--controls-only',action='store_true')
    args=ap.parse_args();P=args.prime
    weights=tuple(map(int,args.weights.split(',')))
    assert len(weights)==5 and all(1<=w<=20 for w in weights)
    assert 0<args.seconds<=1800
    prefix=Path(args.prefix).resolve()
    assert prefix.is_relative_to(Path('swarm/X38/work').resolve())
    prefix.parent.mkdir(parents=True,exist_ok=True)
    start=time.time();core,names,source=read_source(args.stage,P)
    previous.WEIGHTS=weights
    log('CONIC_FINAL_START',time=subprocess.check_output(['date','+%Y-%m-%d %H:%M:%S %Z'],text=True).strip(),
        P=P,stage=args.stage,source=source,weights=weights,parameter_weight=1,
        parameterization='h=3,g=t,s=(t-24)*(t+42)/(48*t)',
        guard='t*(t-24)*(t+42)!=0',seconds_cap=args.seconds)
    rows,clearing=previous.generate(core,P)
    count=previous.check_evaluations(core,rows,clearing,P)
    names=names+['t']
    log('CONIC_GENERATED',P=P,rows=len(rows),variables=names,clearing=clearing,
        parameter_degrees=[max(ex[-1] for ex in r) for r in rows],
        weighted_degrees=[max(sum(ex) for ex in r) for r in rows],terms=[len(r) for r in rows],
        checked_rows=count,generation_seconds=time.time()-start)
    controls(rows,names,weights,P,prefix)
    if args.controls_only:return
    r,info=run_case(Path(str(prefix)+'.ms'),rows,names,P,args.seconds)
    a=r.answer
    good=a.ok and a.is_unit
    log('CONIC_FINAL_OUTCOME',P=P,stage=args.stage,weights=weights,
        outcome='UNIT_CLAIM' if good else 'NO_DECISIVE_ANSWER',total_seconds=time.time()-start)
    if not good:raise SystemExit(2)

if __name__=='__main__':main()
