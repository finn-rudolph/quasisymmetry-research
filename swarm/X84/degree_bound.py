"""Profile-uniform polynomial degree bounds in the three inverse-coordinate graph.

Compute state-degree bounds by exact supports. Physical profiles are scalars.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'X78'))
from irregular_jets import NAMES,exact_rows
from critical_speed import ROWS
from flint import fmpq_mpoly_ctx

def main():
    # Auxiliary second and third jets used solely to verify the two exact pivots.
    field,rr=exact_rows(ROWS)
    source=dict(zip(ROWS,rr))
    names=('t','c','d','x','U','V','Z','it','ic','id','zd','z3','d3','b',*NAMES[25:])
    K=fmpq_mpoly_ctx.get(names)
    g=dict(zip(names,K.gens()))
    t,c,d,x,U,V,Z,it,ic,id_,zd,z3,d3=K.gens()[:13]
    vals=dict(g,s=c+d,y=c-d,s1=U+V,y1=U-V,s2=Z+zd,y2=Z-zd,s3=z3+d3,y3=z3-d3)
    def replace(f):
        args=[vals.get(k,K.constant(0)) for k in NAMES]
        return f.compose(*args)
    C=replace(source['C3'])
    W=replace(source['L4_W11'])
    assert C.derivative(10)==8*t*c and C.derivative(6)==8*t*d
    assert W.derivative(11)==16*t*d and W.derivative(12)==-16*t*c
    # Profiles and beta are scalars in the state-degree calculation.
    weights=[1,1,1,1,0]+[1,1]+[0]*8+[1,1]+[0]*8+[0]*(len(NAMES)-25)
    def deg(f,weights):
        return max(sum(int(v)*k for v,k in zip(e,weights)) for e,co in f.terms())
    c_deg=deg(source['C3'],weights)
    zd_deg=c_deg+2
    # Coefficients Dt,Dc,Dd,Dx,DU,DV,DZ=0,D(1/t),D(1/c),D(1/d).
    # Dt and Dx have degree <=2; D(1/t)=-2(1/t)(s-x), the others have degree 3.
    base=max(3,zd_deg)
    d3_deg=zd_deg+base-1
    wjet=weights.copy()
    for k in ('s2','y2'):wjet[NAMES.index(k)]=zd_deg
    for k in ('s3','y3'):wjet[NAMES.index(k)]=d3_deg
    z3_deg=deg(source['L4_W11'],wjet)+2
    field_max=max(base,z3_deg)
    third=max(z3_deg,d3_deg,zd_deg+field_max-1)
    for j in range(1,11):
        jet_deg=1 if j==1 else zd_deg if j==2 else third+(j-3)*(field_max-1)
        for pref in 'sy':wjet[NAMES.index(pref+str(j))]=jet_deg
    b={k:deg(f,wjet) for k,f in source.items()}
    print('zd degree <=',zd_deg,'z3 degree <=',z3_deg,'polynomial field <=',field_max)
    print('fixed row state-degree bounds',b)
    dmax=max(b.values()); vals=[8]
    for _ in range(5):
        v=vals[-1];vals.append(v*max(dmax,v+field_max-1))
    print('successive component degree bounds',vals)
    print('complete')
if __name__=='__main__':main()
