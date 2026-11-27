# Last updated 2026-11-27 02:20 by X47
"""Projected residual candidate ideals of the rank-two g-edge charts."""
import argparse
from qslib import msolve,singular

def run(path):
    res=msolve.read_answer(path,'g2')
    assert res.ok and res.char==65521 and res.variables==('x','h','s','iv')
    sc=[singular.ring(65521,res.variables,name='rd'),'ideal B='+',\n'.join(res.basis)+';attrib(B,"isSB",1);',
        'ring rl=65521,(iv,x,s,h),lp; ideal C=fglm(rd,B);',
        singular.emit('basis','string(C)')]
    r=singular.run('\n'.join(sc),timeout=25,max_rss_gb=2.0,cores='4-7')
    print(path,r.summary(),r.values['basis'][:3300] if r.ok else r.errors[-700:],flush=True)
    if not r.ok:raise SystemExit(3)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('paths',nargs='+')
    for path in ap.parse_args().paths:run(path)
