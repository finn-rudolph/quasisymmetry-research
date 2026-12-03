"""Rebuild a guarded random position-line ideal and test its emptiness."""
import argparse
import fcntl
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parent.parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(ROOT))
from qslib import msolve

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('prime',type=int)
    ap.add_argument('--kind',default='pencil')
    ap.add_argument('--profile-seed',type=int,default=78361)
    ap.add_argument('--line-seed',type=int,default=79231)
    ap.add_argument('--threads',type=int,default=32)
    ap.add_argument('--timeout',type=int,default=2100)
    ap.add_argument('--memory',type=float,default=112)
    ap.add_argument('--exact',action='store_true')
    args=ap.parse_args()
    scratch=HERE/'scratch'
    scratch.mkdir(exist_ok=True)
    table=scratch/'res_L6.json'
    digest='c691f0f38bc46a244079fc8483cea46d8eb4d46d28d18ae3a6bc8f06d8993cdc'
    with (scratch/'regenerate_L6.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        if not table.exists() or sha256(table.read_bytes()).hexdigest()!=digest:
            subprocess.run([sys.executable,str(HERE/'brief/export_L6.py')],check=True)
        assert sha256(table.read_bytes()).hexdigest()==digest
    opts=['--kind',args.kind,'--prime',str(args.prime),'--profile-seed',str(args.profile_seed),
          '--seed',str(args.line_seed),'--extra','Psi,Nu,Nv','--weight','4']
    subprocess.run([sys.executable,str(HERE/'line_ideal.py'),*opts],check=True)
    file=scratch/f'line_{args.kind}_{args.prime}_{args.line_seed}_p{args.profile_seed}_Psi_Nu_Nv_g4.in'
    out=file.with_suffix('.exact.out' if args.exact else '.unit.out')
    print('input sha256',sha256(file.read_bytes()).hexdigest(),flush=True)
    ret=msolve.run_msolve(file,out,timeout=args.timeout,threads=args.threads,max_rss_gb=args.memory,
                          linalg=2 if args.exact else 44,mode='g1',verbose=2,log_path=out.with_suffix('.log'))
    print(ret.summary(),flush=True)
    if not ret.answer.ok:
        print('Unfinished: no dimension conclusion',flush=True);return 3
    if ret.answer.is_unit:
        print('RESULT: guarded G,Psi,Nu,Nv section is empty; dimension -1.',flush=True);return 0
    if not args.exact:
        print('A nonunit awaits a run with --exact.',flush=True);return 3
    from itertools import combinations
    lm=ret.answer.leading_monomials()
    names=ret.answer.variables
    supports=[set(i for i,e in enumerate(next(iter(msolve.parse_polynomial(m,names)))) if e) for m in lm]
    height=next(k for k in range(len(names)+1) if any(all(set(v)&s for s in supports) for v in combinations(range(len(names)),k)))
    print('RESULT: nonempty section dimension',len(names)-height,'weighted vdim',ret.answer.vdim(),flush=True)
    return 0

if __name__=='__main__':sys.exit(main())
