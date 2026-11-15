"""Factor a recorded quadratic obstruction against the Killing-breaking functional."""
import sys,json
import numpy as np
from mhs_tangent import OUT,P,inv_mod,kernel,rank,mdot

M=int(sys.argv[1]);data=np.load(OUT/f'quadratic_M{M}_p{P}.npz')
ell=data['breaking'][:,0]
at=int(np.flatnonzero(ell)[0]);ep=int(ell[at]);ei=inv_mod(ep)
sym=kernel(ell[None,:])
results=[]
for i,H in enumerate(data['hessians']):
    restrict=mdot(sym.T,mdot(H,sym))
    m=(2*H[:,at]*ei-int(H[at,at])*ei%P*ei%P*ell)%P
    factored=np.array_equal(H,(ell[:,None]*m[None,:]+m[:,None]*ell[None,:])%P*inv_mod(2)%P)
    print('quadratic',i,'restriction to symmetric tangent rank',rank(restrict),
          'factors as breaking * second linear form:',factored,flush=True)
    print('second factor independent of breaking:',rank(np.array([ell,m]))==2,flush=True)
    results.append(dict(index=i,factored=bool(factored),second_factor=m.tolist(),
                        restriction_rank=rank(restrict)))
(OUT/f'factors_M{M}_p{P}.json').write_text(json.dumps(results,indent=2)+'\n')
