"""Standalone clean-checkout cluster generator; no network or extra packages.

Locally run only via swarm/sw run X33. Cluster runner supplies its Python
with python-flint/numpy. All output remains within swarm/X33/.
"""
import argparse, contextlib, gc, io, json, sys, time
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from model import Model
from export_solver import main as export_main

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--prime',type=int,default=32003)
    ap.add_argument('--tag',default=None)
    ap.add_argument('--stage',type=int,default=10)
    ap.add_argument('--fix',default='{}')
    ap.add_argument('--sections',default='0')
    ap.add_argument('--seed',type=int,default=330033)
    ap.add_argument('--off-L',action='store_true')
    a=ap.parse_args();assert 7<=a.stage<=10
    tag=a.tag or f'cluster_full_{"offL_" if a.off_L else ""}p{a.prime}'
    assert '/' not in tag and '..' not in tag
    start=time.time()
    m=Model(a.stage,a.prime,json.loads(a.fix),False,True,True,a.stage==10)
    m.skip_jet_export=True
    for lev in range(3,6):assert not any(m.residual(lev))
    print('CHART_IDENTITY_PASS',a.prime,flush=True)
    for lev in range(6,a.stage+1):
        m.step(lev,lev==a.stage)
        with contextlib.redirect_stdout(io.StringIO()):m.export(f'{tag}_L{lev}')
        print('MODEL',f'swarm/X33/runs/{tag}_L{lev}.json',flush=True)
    if not json.loads(a.fix) and a.stage==10:
        st=m.stats[-1]
        assert st['equations']==45 and st['active']==43,st
        assert st['max_degree']<=7,st
        high=[j for j,n in enumerate(m.names) if int(n.split('_')[0][1:])>=6]
        for f in m.eqs:
            assert all(sum(mon[j] for j in high)<=1 for mon in f.monoms())
        print('STRUCTURE_PASS equations45 active43 degree<=7 high_jointly_affine',flush=True)
    del m;gc.collect()
    source=f'swarm/X33/runs/{tag}_L{a.stage}.json'
    for n in [int(t) for t in a.sections.split(',') if t]:
        export_main([source,'--tag',tag+(f'_section{n}' if n else ''),
                     '--sections',str(n),'--seed',str(a.seed),
                     '--output-dir','swarm/X33/cluster/generated']+(['--off-L'] if a.off_L else []))
    print('GENERATION_DONE seconds',round(time.time()-start,3),flush=True)

if __name__=='__main__':main()
