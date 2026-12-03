"""Build and run the guarded tilted translational-Jordan system in the lane's ignored scratch."""
import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import sys
HERE=Path(__file__).resolve().parent
LANE=HERE.parent
ROOT=LANE.parents[1]
sys.path.insert(0,str(ROOT))
from qslib import msolve

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('prime',type=int)
    ap.add_argument('--n',type=int,default=9)
    ap.add_argument('--threads',type=int,default=32)
    ap.add_argument('--memory',type=float,default=348)
    ap.add_argument('--timeout',type=float,default=43200)
    ap.add_argument('--exact',action='store_true')
    ap.add_argument('--build-only',action='store_true')
    a=ap.parse_args()
    scratch=LANE/'scratch'
    scratch.mkdir(exist_ok=True)
    inp=scratch/f'jordan_tilt_{a.prime}_{a.n}.in'
    gen=[sys.executable,str(HERE/'tilted_jordan.py'),'--prime',str(a.prime),'--n',str(a.n),'--msolve-input',str(inp)]
    env=dict(os.environ)
    env['PYTHONPATH']=os.pathsep.join((str(ROOT),env.get('PYTHONPATH','')))
    if subprocess.run(gen,env=env).returncode:
        print('NO ANSWER: input generation failed.',flush=True);return 3
    parsed=msolve.parse_input(inp.read_text())
    if not parsed.report.ok:
        print('NO ANSWER: strict input lint failed',parsed.report.summary(),flush=True);return 3
    print('input',inp.name,'bytes',inp.stat().st_size,'sha256',hashlib.sha256(inp.read_bytes()).hexdigest(),flush=True)
    if a.build_only:
        print('BUILD COMPLETE, no elimination requested.',flush=True);return 0
    mode='exact' if a.exact else 'unit'
    out=inp.with_suffix('.'+mode+'.out')
    la=2 if a.exact else 44
    print('msolve -g 1 -l',la,'-t',a.threads,flush=True)
    res=msolve.run_msolve(inp,out,timeout=a.timeout,threads=a.threads,max_rss_gb=a.memory,linalg=la,
                        mode='g1',verbose=2,log_path=out.with_suffix('.log'))
    print(res.summary(),flush=True)
    if not res.answer.ok:
        print('NO ANSWER: limited run did not return a complete basis.',flush=True);return 3
    if res.answer.is_unit:
        print('UNIT for the guarded tilted Jordan branch over this characteristic.',flush=True);return 0
    if not a.exact:
        print('NO ANSWER: nonunit must be read with --exact.',flush=True);return 3
    print('NONUNIT. Weighted quotient dimension:',res.answer.vdim(),flush=True);return 0
if __name__=='__main__':
    raise SystemExit(main())
