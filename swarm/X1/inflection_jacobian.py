"""Full regularized S4 Jacobian from direct low columns and Laurent probes.
The polynomial-in-monomial-index proof is in inflection_cache.md. All low
columns/constants are direct AD; only function columns of degree>=30 are
reconstructed, and every point row in those columns is identically zero.
"""
import math
import numpy as np
from inflection_cache import LOSSES

def inflection_jacobian(tw,x,chunk=64):
    assert tw.infl and tw.N==4
    ring=tw.r
    funcs=[nm for nm,sz in tw.lay if sz==tw.K+1 and np.any(tw.free[tw.sl[nm]])]
    high={tw.sl[nm].start+j for nm in funcs for j in range(30,tw.K+1)}
    direct=np.array([i for i in tw.ifree if i not in high])
    blocks=[]
    for offset in range(0,len(direct),chunk):
        sel=direct[offset:offset+chunk];D=np.zeros((tw.nfull,len(sel)),dtype=int)
        D[sel,np.arange(len(sel))]=1
        r,part=tw.residual(x,D);blocks.append(part)
    probe=np.concatenate(blocks,axis=1);obj=probe.dtype==object
    J=np.full((len(r),tw.nx),ring.scalar(0),dtype=object if obj else float)
    full_lookup={int(c):i for i,c in enumerate(tw.ifree)}
    direct_lookup={int(c):i for i,c in enumerate(direct)}
    for p,col in enumerate(direct):J[:,full_lookup[int(col)]]=probe[:,p]
    if tw.K<30:return r,J
    row_lookup={tuple(label):i for i,label in enumerate(tw.labels)}
    factors={j:np.array([ring.scalar(math.comb(j-15,a)%tw.p if tw.p else math.comb(j-15,a)) for a in range(15)],dtype=object if obj else float) for j in range(30,tw.K+1)}
    for tag,R in LOSSES.items():
        harms=sorted({label[1] for label in tw.labels if label[0]==tag})
        valid=max([label[2] for label in tw.labels if label[0]==tag],default=0)
        for harm in harms:
            for d in range(-R,valid-30+1):
                for nm in funcs:
                    vals=np.array([probe[row_lookup[tag,harm,15+a+d],direct_lookup[tw.sl[nm].start+15+a]] for a in range(15)])
                    diffs=[]
                    for a in range(15):
                        diffs.append(vals[0]);vals=ring.red(vals[1:]-vals[:-1])
                    diffs=np.array(diffs)
                    for j in range(30,min(tw.K,valid-d)+1):
                        k=j+d
                        if k<1:continue
                        J[row_lookup[tag,harm,k],full_lookup[tw.sl[nm].start+j]]=ring.red(np.sum(ring.red(diffs*factors[j])))
    return r,J
