# Last updated 2026-11-26 22:47 by X45
"""Exact native samples distinguish the four-obstruction chart and the full native stage 10."""
from pathlib import Path
from qslib import msolve
D=Path(__file__).resolve().parent/'scratch/r1'
for case in ['KU2nd','KP2nd','KUV2nd','mild','double']:
    for typ in ['A','W']:
        name=case+typ+'1'
        path=D/(name+'37.ms')
        f=msolve.extend_input(D/(name+'.ms'),path,['ph-3','ps-7'])
        a=msolve.run_msolve(path,mode='g2',linalg=2,timeout=85,threads=4).answer
        print(name, f.sha256, a.status, a.vdim() if a.status!=msolve.NO_ANSWER else a.reason,flush=True)
