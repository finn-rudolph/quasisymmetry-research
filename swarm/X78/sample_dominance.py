"""Three predeclared finite-field tests for dominance of the position projection."""
import argparse
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
from secrets import randbelow

from flint import nmod_mpoly_ctx
from qslib import exact, msolve
from fibre_ideal import NAMES
from fibre_laurent import build

HERE = Path(__file__).resolve().parent
PRIME = 2013265921
LOWER = (21788,6888,19272,13681,21986,33157,57281)
REGISTRATION = HERE/'sample_dominance_draws.json'
GLOBAL = HERE/'scratch'/f'fibre_{PRIME}_tcd_GP_w1.in'


def register():
    assert exact.is_prime(PRIME) and PRIME%4==1
    with REGISTRATION.open('x') as dest:
        record = dict(prime=PRIME, delta=1, lower=list(LOWER),
                      uniform_sampling='Each coordinate independently 1 + secrets.randbelow(p-1), with replacement.',
                      positions=[[1+randbelow(PRIME-1) for _ in range(3)] for _ in range(3)],
                      equations=['DXi','W12','W21','H22','Psi'], guard='none in solver',
                      seconds_per_solve=15)
        json.dump(record,dest,indent=2)
        dest.write('\n')
    print(REGISTRATION.read_text(),end='')
    print('draw SHA-256',sha256(REGISTRATION.read_bytes()).hexdigest(),flush=True)


def parse_input():
    lines=GLOBAL.read_text().splitlines()
    names=lines[0].split(',')
    assert names==['zg0',*NAMES,'t','c','d'] and int(lines[1])==PRIME and len(lines)==8
    rows=[]
    for line in lines[2:-1]:
        data=msolve.parse_polynomial(line.rstrip(','),names)
        assert all(k[0]==0 for k in data)
        rows.append({k[1:]:val for k,val in data.items()})
    return rows


def specialize(rows,positions):
    R=nmod_mpoly_ctx.get(NAMES,PRIME)
    bounds=[max(max(exp[4+i] for exp in row) for row in rows) for i in range(3)]
    powers=[[pow(y,k,PRIME) for k in range(maxdeg+1)] for y,maxdeg in zip(positions,bounds)]
    result=[]
    for row in rows:
        coeffs=defaultdict(int)
        for exp,coef in row.items():
            coeffs[exp[:4]]+=coef*powers[0][exp[4]]*powers[1][exp[5]]*powers[2][exp[6]]
        result.append(R.from_dict({k:c%PRIME for k,c in coeffs.items() if c%PRIME}))
    return result


def measure():
    raw=REGISTRATION.read_bytes()
    print('draw SHA-256',sha256(raw).hexdigest(),flush=True)
    task=json.loads(raw)
    assert (task['prime'],task['delta'],tuple(task['lower']),task['seconds_per_solve'])==(PRIME,1,LOWER,15)
    draws=task['positions']
    assert len(draws)==3 and all(len(v)==3 and all(0<x<PRIME for x in v) for v in draws)
    assert exact.is_prime(PRIME) and PRIME%4==1
    print('declared positions',draws,flush=True)
    build(PRIME,list('tcd'),True,LOWER,(2,3,5),check=True,weight=1)
    print('global input SHA-256',sha256(GLOBAL.read_bytes()).hexdigest(),flush=True)
    rows=parse_input()
    degrees=[max(sum(k) for k in row) for row in rows]
    print('global total degrees',degrees,flush=True)
    outcomes=[]
    for j,y in enumerate(draws,1):
        polys=specialize(rows,y)
        path=HERE/'scratch'/f'sample_dominance_{PRIME}_{j}.in'
        msolve.write_input(path,polys,PRIME,variables=NAMES)
        print('draw',j,y,'input SHA-256',sha256(path.read_bytes()).hexdigest(),flush=True)
        ret=msolve.run_msolve(path,path.with_suffix('.out'),timeout=15,mode='g1',
                              threads=4,linalg=2,verbose=2,max_rss_gb=2,
                              log_path=path.with_suffix('.log'))
        print(ret.summary(),flush=True)
        outcomes.append(bool(ret.answer.ok and ret.answer.is_unit))
        if not outcomes[-1]: print(ret.log_tail[-600:],flush=True)
    print('all three dispositions',outcomes,flush=True)
    if all(outcomes):
        delta=max(degrees)**4
        miss=Fraction(4*(delta-1),PRIME-1)
        print('degree bound',delta,'one test',str(miss),float(miss),
              'three tests',str(miss**3),float(miss**3),flush=True)
    else:
        print('The predeclared all-unit event did not occur.',flush=True)
        raise SystemExit(3)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=('register','measure'))
    if parser.parse_args().action=='register':
        register()
    else:
        measure()
