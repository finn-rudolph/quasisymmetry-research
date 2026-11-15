"""Five-probe reconstruction of generic planar S5 g4 mixed derivatives."""
from fractions import Fraction
import numpy as np

def falling(j,t):
    value=1
    for k in range(t):value*=j-k
    return value

def reconstruction(labels,j):
    assert j>=6
    lookup={tuple(label):i for i,label in enumerate(labels)}
    result=[]
    for i,(tag,harm,d) in enumerate(labels):
        delta=d-j
        if delta<-4:continue
        t=max(0,-delta);qs=list(range(max(1,1-delta),6))
        terms=[]
        for q in qs:
            coefficient=Fraction(falling(j,t),falling(q,t))
            for u in qs:
                if u!=q:coefficient*=Fraction(j-u,q-u)
            row=lookup[(tag,harm,delta+q)]
            terms.append((q,row,coefficient))
        result.append((i,terms))
    return result

def reconstruct(probes,labels,j,scalar,zero,red=lambda x:x):
    """probes[q] is the physical unit-shift difference of lower Jacobians."""
    shape=probes[1].shape
    out=np.full(shape,zero,dtype=probes[1].dtype)
    for i,terms in reconstruction(labels,j):
        for q,row,c in terms:
            out[i]=red(out[i]+red(probes[q][row]*scalar(c)))
    return out
