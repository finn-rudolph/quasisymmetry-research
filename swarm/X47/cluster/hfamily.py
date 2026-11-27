# Last updated 2026-11-27 00:19 by X47
"""Probe uniform h³ on the complete strict chart of (h,sg+16z²-2z) at 65521."""
import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import sys

sys.path.insert(0,'swarm/X47')
from qslib import msolve,singular
from edgeforms import build
from hchart import transform
from hstrict import strict
from hthick import write

def main(a):
    p=65521
    a.out.mkdir(parents=True,exist_ok=True)
    src=a.core or a.out/'coreq.pkl'
    if not a.core:
        subprocess.run([sys.executable,'swarm/M107/prior/coreq107.py','--out',str(src)],check=True)
    ns,R,rows=build(src)
    print('exact core file hash',hashlib.sha256(src.read_bytes()).hexdigest(),flush=True)
    fs=strict(R,transform(R,rows),'finite')
    fs=[R.from_dict({m:c for m,c in f.terms() if m[3]<=3}) for f in fs]
    f=a.out/('h3_g%d.ms'%a.gw)
    write(f,R,fs,3,a.gw)
    if a.write_only:return
    ans=msolve.run_msolve(f,mode='g2',threads=a.threads,timeout=a.seconds,max_rss_gb=a.gb,linalg=2,max_pairs=300)
    print('exact modular F4',ans.summary(),flush=True)
    if not ans.answer.ok:raise SystemExit(3)
    B=ans.answer.basis
    if ans.answer.is_unit:
        print('UNIT on the thick chart: complete at p',flush=True);return
    vs=['x','w','a','s','z','iv','h']
    sc=[singular.ring(p,vs),'ideal B='+',\n'.join(B)+';', 'attrib(B,"isSB",1);',
        'poly rem3=reduce(h^3,B);',singular.emit('D1','rem3==0'),singular.emit('remainder_terms','size(rem3)'),
        singular.emit('dim','dim(B)'),singular.emit('size','size(B)')]
    ck=singular.run('\n'.join(sc),timeout=a.seconds,max_rss_gb=a.gb)
    print('h^3 normal form',ck.summary(),ck.values if ck.ok else ck.reason,flush=True)
    if not ck.ok:raise SystemExit(3)
    print('basis content sha256',hashlib.sha256('\n'.join(B).encode()).hexdigest(),flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('out',type=Path);ap.add_argument('--core',type=Path);ap.add_argument('--gw',type=int,default=16)
    ap.add_argument('--threads',type=int,default=8);ap.add_argument('--seconds',type=int,default=3300);ap.add_argument('--gb',type=float,default=27)
    ap.add_argument('--write-only',action='store_true')
    main(ap.parse_args())
