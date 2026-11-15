import numpy as np
from exact_tower import Tower
from rank_mod import rankmod
for p,seed in [(65537,1),(786433,2)]:
    tw=Tower(4,75,p,False,True);d=np.load(f'swarm/X1/runs/J_N4_K75_p{p}_s{seed}_pl0_in1.npz');J=d['J']
    r0=rankmod(J[:-12],p);r1=rankmod(J,p)
    print('INFLECTION POINT ROWS',p,'Phi_rank',r0,'full_rank',r1,'increment',r1-r0,flush=True)
