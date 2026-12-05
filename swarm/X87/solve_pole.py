"""Run one linted pole system with explicit linear algebra and record the answer."""
import argparse
from pathlib import Path
from qslib import msolve

def solve(src,out,timeout,threads,linear):
    lint=msolve.lint_file(src)
    if not lint.ok:raise ValueError(lint.errors)
    run=msolve.run_msolve(src,out,mode="g2",timeout=timeout,threads=threads,linalg=linear,
                          max_pairs=2000,log_path=str(out)+".log")
    print(run.summary(),flush=True)
    if not run.answer.ok:raise SystemExit(3)
    print("unit",run.answer.is_unit,"basis length",len(run.answer.basis),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("src",type=Path);p.add_argument("out",type=Path)
    p.add_argument("--timeout",type=float,default=120);p.add_argument("--threads",type=int,default=3)
    p.add_argument("--linear",type=int,choices=[2,44],default=44)
    o=p.parse_args()
    solve(o.src,o.out,o.timeout,o.threads,o.linear)
