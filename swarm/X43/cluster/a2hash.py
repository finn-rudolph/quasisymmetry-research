# Last updated 2026-11-26 19:04 by X43
"""Generate M85's k=1 input with the production transform and record its identity."""
import hashlib
import os
import runpy
import subprocess
import sys
from pathlib import Path
from qslib import msolve

source=Path(sys.argv[1]); dest=Path(sys.argv[2]); dest.mkdir(parents=True,exist_ok=True)
def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()
print('SYS',source.name,sha(source),flush=True)
def identify(path,**kwargs):
    data=msolve.parse_input(Path(path).read_text())
    assert data.report.ok and data.char==65521
    print('A2 k1',Path(path).name,sha(path),flush=True)
    raise SystemExit(0)
msolve.run_msolve=identify
spec,order=subprocess.check_output(['bash','-c','. swarm/M85/work/units85.sh; echo "$U_a2vwt"; echo "${ORD[a2vwt]}"'],text=True).splitlines()
os.environ['M83_ORDER']=order
sys.argv=['swarm/M85/work/ffam.py',str(source),'65521','a2vwt',spec,'1',str(dest),'block','2','100']
runpy.run_path(sys.argv[0],run_name='__main__')
