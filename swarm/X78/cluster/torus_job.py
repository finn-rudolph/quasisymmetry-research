"""Guarded five-dimensional (t,cd) section of the complete first-derivative locus."""
import argparse
import fcntl
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE.parents[1]))
from torus_level6 import calculate


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('prime',type=int)
    ap.add_argument('--seconds',type=int,default=650)
    ap.add_argument('--exact-seconds',type=int,default=340)
    ap.add_argument('--threads',type=int,default=16)
    ap.add_argument('--memory',type=float,default=26)
    args=ap.parse_args()
    scratch=HERE/'scratch';scratch.mkdir(exist_ok=True)
    path=scratch/'res_L6.json'
    digest='c691f0f38bc46a244079fc8483cea46d8eb4d46d28d18ae3a6bc8f06d8993cdc'
    with (scratch/'regenerate_L6.lock').open('a') as handle:
        fcntl.flock(handle,fcntl.LOCK_EX)
        if not path.exists() or sha256(path.read_bytes()).hexdigest()!=digest:
            subprocess.run([sys.executable,str(HERE/'brief/export_L6.py')],check=True)
        assert sha256(path.read_bytes()).hexdigest()==digest
    def run(exact,seconds):
        return calculate(args.prime,'full',0,seconds,args.memory,True,args.threads,'product',False,exact,1,True)
    result=run(False,args.seconds)
    if result in ('nonunit','crash'):result=run(True,args.exact_seconds)
    if result not in ('unit','exact'):raise SystemExit(3)

if __name__=='__main__':main()
