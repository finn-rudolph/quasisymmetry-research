"""Full exact GS jet cross-check of X6's rational nontransverse critical point."""
import sys,json
sys.path.insert(0,'swarm/M8');sys.path.insert(0,'swarm/L3');sys.path.insert(0,'swarm/P1')
from zj import P,Layout,build,q,inv_mod
from serp import Ser,P as PP
from gs_seed import gs_phi
from seeds import axi
from fast_limits import get,rank
from normalized_saturation import normalized,saturated_columns
import numpy as np
assert P==PP
cert=json.load(open('swarm/X6/runs/rational_counterexample.json'))
fc=[q(v) for v in ['1','1/20','0',cert['f4'],'14','6','13','5']]
gc=[q(v) for v in ['1','1/10','6','18','14','17','14','6']]
pc=[1,1,0];qc=[1,2,0];n=8
phi=gs_phi(n,1,fc,gc,pc,qc);integ=phi+phi*phi
F=(Ser.const(4,n)+2*integ).sqrt(2)
B=axi(7,1,0,phi.a,F.a);lay=Layout(8);A,_=build(B,8,lay)
out=get(A,B,lay,seed=6150)
assert out['rankA']==466 and out['rankQ']==304 and out['intersection']==1 and out['augmented_rank']==471 and out['certified']
assert out['low_projection']==[3,6,6,6,6,7]
bn=normalized(B);an,_=build(bn,8,lay);wn=saturated_columns(bn,lay)
assert rank(np.hstack([an,wn]))==471
print('PASS full rational GS counterexample, prime',P,'f4 residue',fc[3],out,flush=True)
print('nonzero real-Hessian determinant reduces to',q(cert['hessian_det']),flush=True)
