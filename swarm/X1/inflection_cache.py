"""Exact finite-difference reconstruction of regularized high-tail Jacobians.
See inflection_cache.md. K43 monomial probes15..29 suffice; background
coefficients through28 and profile constants must stay fixed.
"""
import math
import numpy as np

LOSSES={'phi2':1,'phi3':6,'phi4':9,'phi5':14}

def make_cache(tw,x):
    assert tw.infl and tw.N==4 and tw.K>=43
    funcs=[nm for nm,sz in tw.lay if sz==tw.K+1 and np.any(tw.free[tw.sl[nm]])]
    D=np.zeros((tw.nfull,15*len(funcs)),dtype=int)
    for f,nm in enumerate(funcs):
        for a in range(15):D[tw.sl[nm].start+15+a,15*f+a]=1
    _,J=tw.residual(x,D)
    lookup={tuple(label):i for i,label in enumerate(tw.labels)}
    harmonics={tag:sorted({label[1] for label in tw.labels if label[0]==tag}) for tag in LOSSES}
    cache={};ring=tw.r
    for tag,R in LOSSES.items():
        for harm in harmonics[tag]:
            for d in range(-R,15-R):
                for f,nm in enumerate(funcs):
                    vals=np.array([J[lookup[tag,harm,15+a+d],15*f+a] for a in range(15)])
                    diffs=[]
                    for a in range(15):
                        diffs.append(vals[0]);vals=ring.red(vals[1:]-vals[:-1])
                    cache[tag,harm,d,nm]=np.array(diffs)
    return cache

def high_matrix(tw,cache,h):
    assert tw.infl and tw.N==4 and tw.K>=43 and h>=tw.K-14
    funcs=[nm for nm,sz in tw.lay if sz==tw.K+1 and np.any(tw.free[tw.sl[nm]])]
    idx=np.array([tw.sl[nm].start+j for nm in funcs for j in range(h,tw.K+1)])
    ring=tw.r;obj=next(iter(cache.values())).dtype==object
    J=np.full((len(tw.labels),len(idx)),ring.scalar(0),dtype=object if obj else float)
    col=0
    for nm in funcs:
        for j in range(h,tw.K+1):
            fac=np.array([ring.scalar(math.comb(j-15,a)%tw.p if tw.p else math.comb(j-15,a)) for a in range(15)],dtype=object if obj else float)
            for i,(tag,harm,k) in enumerate(tw.labels):
                if tag not in LOSSES:continue
                d=k-j;R=LOSSES[tag]
                if -R<=d<=14-R:
                    vals=ring.red(cache[tag,harm,d,nm]*fac)
                    J[i,col]=ring.red(np.sum(vals))
            col+=1
    return idx,J
