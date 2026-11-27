# Last updated 2026-11-27 00:22 by X47
"""Compare the exact native stage-9 core with the modular exporter; audit all subsequent scalar divisions mod p."""
import argparse
import hashlib
import pickle
from types import SimpleNamespace
from pathlib import Path
from fractions import Fraction

from native import j48
import plane

def main(a):
    p=a.prime
    ns,D=pickle.loads(Path(a.core).read_bytes())
    R,names,rows,par,_=j48.build_raw(9,'0','sym',p,quiet=True)
    rows,pivots,guards,_=j48.eliminate(rows,R,names,par,verbose=False)
    active=j48.active(rows,names)
    assert active==ns and set(guards)<=set(['s','g1'])
    ix=[names.index(n) for n in ns]
    def reduced(d):
        return tuple(sorted((m,v) for m,q in d.items() if (v:=q[0]*pow(q[1],-1,p)%p)))
    Q={reduced(d) for d in D}
    M={tuple(sorted((tuple(m[i] for i in ix),int(c)%p) for m,c in f.terms())) for f in rows}
    assert Q==M
    print('model J raw-to-core replay at',p,'canonical rows',len(M),'guards',guards,'identical to Q reduction',flush=True)
    original=plane.norm
    def unitnorm(f):
        if f:
            c=f.leading_coefficient()
            assert int(c.p)%p and int(c.q)%p
        return original(f)
    plane.norm=unitnorm
    for value in ('','1/24','1/32'):
        plane.run(SimpleNamespace(core=a.core,z=value,p=p,time=45,save=a.out if not value else ''))
    print('all monic row normalizations were units',p,flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('core');ap.add_argument('out');ap.add_argument('prime',type=int)
    main(ap.parse_args())
