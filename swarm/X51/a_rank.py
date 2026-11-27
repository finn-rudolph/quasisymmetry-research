# Last updated 2026-11-27 15:06 by X51
"""Projected quadratic test on F at pole-chart rank divisor R=0."""
import argparse
from itertools import combinations
from a_f2 import geometry, det, LANE
from a_residue import P
from qslib import msolve


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--limit",type=int,default=10)
    ap.add_argument("--timeout",type=int,default=90)
    ap.add_argument("--line",action="store_true")
    ap.add_argument("--normal-unit",type=int,choices=[0,1,2])
    ap.add_argument("--guard-weight",type=int,default=1)
    ap.add_argument("--generate",action="store_true")
    args=ap.parse_args()
    r,J,Q,R,labels,tangent=geometry(P)
    h,s,ih,iss,b,e42=r.ctx.gens()
    rows=sorted([a+[q] for a,q in zip(J,Q) if any(a)],key=lambda a:sum(map(len,a)))
    polynomials={}
    D=R.derivative(5)
    assert D and D.degrees()[-1]==0 and R.degrees()[-1]==1
    print("R's e4_2 pivot",D,flush=True)
    # The four-minors test compatibility for every rank-three tangent chart.
    for jj in [(0,1,3,4),(0,2,3,4),(1,2,3,4)]:
        for comb in combinations(rows[:args.limit],4):
            value=r.norm(det([[row[j] for j in jj] for row in comb]))
            if not value:
                continue
            _, rem=r.divide(value,R)
            f=r.clear(rem)[0]
            if not f:
                continue
            f=f/(h**min(e[0] for e in f.monoms())*s**min(e[1] for e in f.monoms()))
            f*=pow(int(f.leading_coefficient()),-1,P)
            polynomials[str(f)]=f
    cuts=[r.clear(f)[0] for f in [R]]
    fs=[*polynomials.values(),*cuts]
    guard=h*s
    if args.normal_unit is not None:
        guard*=r.clear(tangent[args.normal_unit])[0]
    used=["ph","ps","e3_1","e4_2"]
    if args.line:
        img=[3+5*h,7+11*h,r.zero,r.zero,b,e42]
        fs=[f.compose(*img) for f in fs]
        guard=guard.compose(*img)
        used.remove("ps")
    print("minors",len(polynomials),"term range",(min(map(len,fs)),max(map(len,fs))),flush=True)
    patch = "" if args.normal_unit is None else f"_n{args.normal_unit}"
    path=LANE/"scratch"/f"FR0_{'line' if args.line else 'plane'}_{args.limit}{patch}_g{args.guard_weight}.ms"
    w=msolve.write_input(path,fs,P,used,guards=[guard],guard_weight=args.guard_weight)
    print("input",w.sha256,flush=True)
    if args.generate:
        return
    run=msolve.run_msolve(path,mode="g2",linalg=2,threads=4,timeout=args.timeout)
    print(run.summary(),flush=True)
    if not run.answer.ok:
        raise SystemExit(3)
    print("vdim",run.answer.vdim(),flush=True)
    if not run.answer.is_unit:
        for f in run.answer.basis:
            if len(str(f))<135: print(f)


if __name__=="__main__":
    main()
