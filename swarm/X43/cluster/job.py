# Last updated 2026-11-26 18:29 by X43
"""One exact plane T1f job. Use a private scratch directory per unit and weight."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

sys.path.insert(0,'swarm/X43/work')
from inputs import config, digest, make, spec
from contract import contract
from qslib import msolve

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('unit',choices=list(config)); ap.add_argument('weight',type=int,choices=[1,4])
    ap.add_argument('--line-control',action='store_true',help='compare rtT on g0=6 with M83 before production')
    ap.add_argument('scratch',type=Path); ap.add_argument('--threads',type=int,default=16)
    ap.add_argument('--time',type=int,default=118800); ap.add_argument('--post-time',type=int,default=43200)
    ap.add_argument('--memory',type=float,default=340)
    a=ap.parse_args()
    d=a.scratch.resolve(); d.mkdir(parents=True,exist_ok=True)
    src=d/'plane.ms'
    if not src.exists():
        subprocess.run([sys.executable,'swarm/M72/prior/chart72.py','--spec','plane','--chart','N','--ratio','1',
                        '--stage','10','--p','65521','--outdir',str(d),'--out','plane'],check=True)
    assert digest(src)==Path('swarm/X43/cluster/hashes.txt').read_text().splitlines()[2].split()[1]
    make(src,d,[a.unit],[a.weight],False)
    target=d/f'{a.unit}_cert_g{a.weight}.ms'
    hashes=dict(l.split() for l in Path('swarm/X43/cluster/hashes.txt').read_text().splitlines()[2:])
    assert digest(target)==hashes[target.name]
    if a.line_control:
        assert a.unit=='rtT' and a.weight==1
        target=d/'rtT_line.ms'
        subprocess.run([sys.executable,'swarm/X43/prior/gen43.py','unit',str(src),str(target),'--spec',spec('rtT'),'--line','0,1,6,0','--extra','Z'],check=True)
    run=msolve.run_msolve(str(target),timeout=a.time,mode='g2',threads=a.threads,
                          verbose=2,linalg=2,log_path=str(target)+'.log')
    print(run.summary(),flush=True)
    if not run.answer.ok:
        return 3
    s=dict(x.split('=') for x in spec(a.unit).split(';'))
    th=s.get('th') or '*'.join(s['bd'].split(','))
    f='('+th+')^'+str(config[a.unit][0])
    if a.line_control:
        poly='t^8+57049*t^7+4926*t^6+17977*t^5+45846*t^4+53156*t^3+62255*t^2+64663*t+18251'
        return 0 if contract(target,f,['t'],a.post_time,a.memory,poly) else 3
    return 0 if contract(target,f,['h0','g0'],a.post_time,a.memory,'') else 3

if __name__=='__main__':
    sys.exit(main())
