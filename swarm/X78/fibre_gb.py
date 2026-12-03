"""Compute the exact finite-field leading ideal from fibre_ideal.py."""
import argparse
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]))
from qslib import msolve


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('input',type=Path)
    ap.add_argument('--timeout',type=int,default=180)
    ap.add_argument('--memory',type=float,default=2)
    ap.add_argument('--threads',type=int,default=4)
    ap.add_argument('--mode',choices=('g1','solve','g2'),default='g1')
    ap.add_argument('--unit',action='store_true')
    args=ap.parse_args()
    if not args.input.exists(): raise SystemExit('generate the input with fibre_ideal.py first')
    output=args.input.with_suffix('.'+args.mode+'.out')
    r=msolve.run_msolve(args.input,output,timeout=args.timeout,mode=args.mode,linalg=44 if args.unit else 2,
                        threads=args.threads,verbose=2,max_rss_gb=args.memory,log_path=output.with_suffix('.log'))
    print(r.summary(),flush=True)
    if not r.answer.ok:
        print(r.stderr_tail[-850:],flush=True)
        raise SystemExit(3)
    if args.unit:
        if not r.answer.is_unit: raise SystemExit('rerun with exact linear algebra to read the nonunit answer')
        return
    if args.mode=='solve':
        print('dimension',r.answer.dimension,'degree',r.answer.degree,'sha256',sha256(output.read_bytes()).hexdigest())
        return
    lms=r.answer.leading_monomials(); names=r.answer.variables
    if r.answer.is_unit:
        print('dimension -1'); return
    supports=[{i for i,e in enumerate(next(iter(msolve.parse_polynomial(m,names)))) if e} for m in lms]
    height=next(k for k in range(len(names)+1) if any(all(set(c)&s for s in supports) for c in combinations(range(len(names)),k)))
    print('dimension',len(names)-height,'vdim',r.answer.vdim(),'leading ideal sha256',sha256(output.read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':main()
