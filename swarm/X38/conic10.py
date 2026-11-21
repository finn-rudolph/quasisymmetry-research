# Last updated 2026-11-21 15:47 by X38 (Codex, conic-route collaborator)
"""Cheap capped CORE10 test on the existing certificate-cover conic.

Plane h=3; g=t; s=(t-24)*(t+42)/(48*t). Clear only powers of the
already-guarded t in each row, using the minimal termwise exponent L.
Kummer weights (2,4,1,3,2) implement the existing weighted line formulation.
Every row is independently checked at t=11,17 before qslib writes or runs it.
Run only through swarm/sw run X38. All writes are below swarm/X38/work/.
"""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import pickle
import sys
import time

sys.path.insert(0, 'swarm/M46')
import m46lib
from qslib import msolve

WEIGHTS=(2,4,1,3,2)
NAMES=['s1v','s2v','nr2','nr3','ni2','t']


def log(event, **record):
    print(event, json.dumps(record, sort_keys=True), flush=True)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def multiply(a,b,P):
    result={}
    for i,x in a.items():
        for j,y in b.items():
            result[i+j]=(result.get(i+j,0)+x*y)%P
    return {i:x for i,x in result.items() if x}


def generate(core,P):
    # Integer numerator N=t^2+18t-1008; denominators are handled separately.
    numerator={0:-1008%P,1:18,2:1}
    powers=[{0:1}]
    max_s=max(c for row in core for cp in row.values() for a,b,c in cp)
    for k in range(max_s):powers.append(multiply(powers[-1],numerator,P))
    inverse48=pow(48,-1,P)
    rows=[];clearing=[]
    for row in core:
        L=max([0]+[c-b for cp in row.values() for a,b,c in cp])
        clearing.append(L);result={}
        for exponents,cp in row.items():
            weighted=tuple(int(e)*w for e,w in zip(exponents,WEIGHTS))
            for (a,b,c),coefficient in cp.items():
                shift=L+b-c
                assert shift>=0
                value=int(coefficient)%P*pow(3,a,P)%P*pow(inverse48,c,P)%P
                for k,nc in powers[c].items():
                    key=weighted+(shift+k,)
                    result[key]=(result.get(key,0)+value*nc)%P
        rows.append({e:c for e,c in result.items() if c})
    return rows,clearing


def check_evaluations(core,rows,clearing,P):
    """Direct source coefficient evaluation, independent of N-power expansion."""
    checked=0
    for t in (11,17):
        numerator=((t-24)*(t+42))%P
        assert t%P and numerator
        s=numerator*pow(48*t%P,-1,P)%P
        assert (48*t*s-(t-24)*(t+42))%P==0
        for index,(source,generated,L) in enumerate(zip(core,rows,clearing)):
            direct={}
            for exponent,coefficients in source.items():
                value=sum(int(c)*pow(3,a,P)*pow(t,b,P)*pow(s,d,P)
                          for (a,b,d),c in coefficients.items())%P
                value=value*pow(t,L,P)%P
                if value:
                    ew=tuple(int(e)*w for e,w in zip(exponent,WEIGHTS))
                    direct[ew]=value
            actual={}
            for exponent,c in generated.items():
                key=exponent[:-1]
                actual[key]=(actual.get(key,0)+c*pow(t,exponent[-1],P))%P
            actual={e:c for e,c in actual.items() if c}
            assert direct==actual,('conic transformation check failed',P,t,index)
            checked+=1
        log('DIRECT_EVALUATION_PASS',P=P,t=t,s=s,rows=len(rows))
    return checked


def main():
    p=argparse.ArgumentParser()
    p.add_argument('prime',type=int,choices=(2147483647,2147483629))
    p.add_argument('--seconds',type=float,default=90)
    p.add_argument('--output')
    p.add_argument('--generate-only',action='store_true')
    args=p.parse_args();P=args.prime
    assert 0<args.seconds<=120,'this is a cheap capped continuation, not a new campaign'
    out=Path(args.output or 'swarm/X38/work/conic10_%d.ms'%P).resolve()
    assert out.is_relative_to(Path('swarm/X38/work').resolve()),'output must be X38 scratch'
    out.parent.mkdir(parents=True,exist_ok=True)
    # Prevent the imported loader from rebuilding its cache in another lane.
    assert Path(m46lib.CACHE).is_file(),'CORE10 cache missing; do not write another lane'
    with open(m46lib.CACHE,'rb') as f:cached=pickle.load(f)
    assert cached.get('_src_sha256')==m46lib.CORE_SHA256,'stale CORE10 cache'
    del cached
    start=time.time()
    core=m46lib.load_core('stage10')
    log('CONIC_START',time=datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        P=P,source='CORE10 stage10, all19 rows',source_sha256=m46lib.CORE_SHA256,
        cache_sha256=sha(m46lib.CACHE),parameterization='h=3,g=t,s=(t-24)*(t+42)/(48*t)',
        guard='t*(t-24)*(t+42)!=0',weights=WEIGHTS,seconds_cap=args.seconds)
    rows,clearing=generate(core,P)
    count=check_evaluations(core,rows,clearing,P)
    guard={(0,0,0,0,0,1):-1008%P,
           (0,0,0,0,0,2):18,
           (0,0,0,0,0,3):1}
    info=msolve.write_input(out,rows,P,NAMES,guards=[guard])
    # qslib reparses the exact text internally; the runner also lints it.
    log('CONIC_INPUT',P=P,source_rows=len(rows),written_polynomials=info.n_polys,
        zero_rows=[i for i,r in enumerate(rows) if not r],
        clearing_exponents=clearing,
        parameter_degrees=[max((e[-1] for e in row),default=-1) for row in rows],
        weighted_total_degrees=[max((sum(e) for e in row),default=-1) for row in rows],
        term_counts=[len(row) for row in rows],variables=list(info.variables),
        input_sha256=info.sha256,checked_row_specializations=count,
        generation_seconds=time.time()-start)
    if args.generate_only:return
    result=msolve.run_msolve(out,output_path=str(out)+'.gb.txt',timeout=args.seconds,
        mode='g2',threads=1,max_pairs=300,linalg=44,verbose=2,
        log_path=str(out)+'.solver.txt')
    answer=result.answer
    decisive=answer.ok and answer.is_unit
    log('CONIC_RESULT',P=P,status='UNIT_CLAIM' if decisive else 'NO_DECISIVE_ANSWER',
        engine_status=answer.status,reason=answer.reason,seconds=result.seconds,
        peak_KiB=result.max_rss_kb,returncode=result.returncode,timed_out=result.timed_out,
        input_sha256=info.sha256,output_sha256=sha(result.output_path) if Path(result.output_path).is_file() else None,
        command=list(result.command),total_seconds=time.time()-start)
    if result.stderr_tail:
        print('SOLVER_TAIL_BEGIN',flush=True)
        print(result.stderr_tail[-6000:],flush=True)
        print('SOLVER_TAIL_END',flush=True)
    if not decisive:raise SystemExit(2)


if __name__=='__main__':main()
