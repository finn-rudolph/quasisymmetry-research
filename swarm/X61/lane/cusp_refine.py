"""Repeat two-section shooting on finer grids for the isolated cusp-pair hits."""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import root

from cusp_pair import residual,global_par

def main():
    trials=[json.loads(line) for f in sorted(Path('runs').glob('cusppair_*.jsonl'))
            for line in f.read_text().splitlines()]
    for idx in (375,8):
        rec=next(r for r in trials if r['idx']==idx and r['force']==False)
        counts=rec['counts'];v=np.array(rec['v']);steps=[]
        def fun(v,dt):
            return residual(v,counts,dt,np.ones(4))[0]
        for dt in (.0015,.0007,.00035,.000175):
            r=root(lambda s:fun(s,dt),v,tol=3e-12)
            v=r.x
            steps.append({'dt':dt,'fit':max(abs(fun(v,dt))),
                          'checked':max(abs(fun(v,dt*.55)))})
        gap,Y=residual(v,counts,.000095,np.ones(4))
        _,_,k=global_par(v)
        print(json.dumps(dict(seed=idx,v=v.tolist(),counts=counts,steps=steps,
                              final_gap=max(abs(gap)),K_cusp=k,times=Y[:,0].tolist())))
if __name__=='__main__':main()
