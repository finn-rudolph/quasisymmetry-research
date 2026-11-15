"""Optional five-g4-probe implementation; validate before search use."""
from decimal import Decimal
import numpy as np
from mixed_operator import reconstruct
from projected_jacobian import projected_matrix

def fast_projected_jacobian(x,J,r,idx,weights,scales,affine_positions,
                            jacobian,digits,g4_start,labels,progress=None):
    yp=list(affine_positions);lp=[j for j in range(len(idx)) if j not in set(yp)]
    A=J*weights[:,None]*scales[None,:];wr=r*weights
    # Phi6 last retained degree+4=K-8, the largest active g4 degree.
    max_g4=max(d for tag,h,d in labels if tag=='phi6')+4
    gcols={int(idx[j])-g4_start:j for j in yp if 1<=int(idx[j])-g4_start<=max_g4}
    assert set(gcols)==set(range(1,max_g4+1))
    direct=[j for j in yp if j not in set(gcols.values())]
    nprobe=5+len(direct);count=0;probes={};constant_rows={}
    for q in range(1,6):
        shifted=x.copy();shifted[g4_start+q]+=1
        probes[q]=jacobian(shifted)[:,lp]-J[:,lp]
        count+=1
        if progress:progress(count,nprobe)
    for j in direct:
        shifted=x.copy();shifted[idx[j]]+=scales[j]
        mixed=(jacobian(shifted)[:,lp]-J[:,lp])*weights[:,None]*scales[lp][None,:]
        constant_rows[j]=wr@mixed;count+=1
        if progress:progress(count,nprobe)
    rows=[];inverse={position:degree for degree,position in gcols.items()}
    def scalar(c):return Decimal(c.numerator)/Decimal(c.denominator)
    for j in yp:
        if j in constant_rows:rows.append(constant_rows[j]);continue
        degree=inverse[j]
        raw=probes[degree] if degree<=5 else reconstruct(probes,labels,degree,scalar,Decimal(0))
        mixed=raw*scales[j]*weights[:,None]*scales[lp][None,:]
        rows.append(wr@mixed)
    B,lp,info=projected_matrix(A,wr,yp,np.array(rows,dtype=object),digits)
    info['mixed_operator_probes']=nprobe
    return B,lp,info
