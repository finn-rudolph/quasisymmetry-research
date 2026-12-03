"""Prepare and solve a guarded four-dimensional position-pencil section."""
import argparse
from hashlib import sha256
from itertools import combinations

from line_four import HERE,build
from line_four_balance import build as balance
from qslib import msolve


def run(p,group,span,seconds,mode,expected_unit):
    build(p,mode)
    target=HERE/'scratch'/f'line4_{p}_{mode}_{group}_w1.in'
    if span is not None:
        balance(target,span)
        target=target.with_suffix(f'.balanced{span}x0.in')
    ret=msolve.run_msolve(target,target.with_suffix('.run.out'),mode='g1',timeout=seconds,threads=4,
                          linalg=44 if expected_unit else 2,max_rss_gb=1.68,verbose=2,
                          log_path=target.with_suffix('.run.log'))
    print(ret.summary(),flush=True)
    if not ret.answer.ok:
        print(ret.stderr_tail[-640:],flush=True);return False
    if expected_unit:
        if not ret.answer.is_unit:
            print('Nonunit probabilistic output needs exact rerun.');return False
        print('guarded dimension -1',flush=True)
    elif ret.answer.is_unit:print('guarded dimension -1',flush=True)
    else:
        names=ret.answer.variables
        supports=[]
        for term in ret.answer.leading_monomials():
            e=next(iter(msolve.parse_polynomial(term,names)))
            supports.append({i for i,p in enumerate(e) if p})
        ht=next(n for n in range(len(names)+1) if any(all(set(c)&s for s in supports) for c in combinations(range(len(names)),n)))
        print('guarded dimension',len(names)-ht,'quotient length',ret.answer.vdim(),flush=True)
    print('leading ideal sha256',sha256(target.with_suffix('.run.out').read_bytes()).hexdigest(),flush=True)
    return True


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('prime',type=int,choices=[65521,65537]);ap.add_argument('group',choices=['G','GP','full'])
    ap.add_argument('--span',type=int);ap.add_argument('--timeout',type=int,default=90)
    ap.add_argument('--section',choices=['fixed_a','mixed_e','slope_a'],default='fixed_a')
    ap.add_argument('--unit',action='store_true')
    ns=ap.parse_args()
    assert 0<ns.timeout<=100
    raise SystemExit(0 if run(ns.prime,ns.group,ns.span,ns.timeout,ns.section,ns.unit) else 3)
