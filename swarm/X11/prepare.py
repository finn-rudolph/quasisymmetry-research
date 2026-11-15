"""Convert a fixed stage-10 fresh seed to a committed free stage-11 checkpoint."""
from search import *
p=argparse.ArgumentParser();p.add_argument('source');p.add_argument('tag')
p.add_argument('C0',type=float);p.add_argument('u0',type=float);a=p.parse_args()
S=mk(10,.3,C0=a.C0,Xe0=a.u0);y=load_vec(a.source)
print('SOURCE constraint',np.linalg.norm(Stage(S).F(y)),flush=True)
T=mk(11,.3,free=True);z=rescale(S,y,T)
np.save(OUT/(a.tag+'.npy'),z);np.savetxt(OUT/(a.tag+'_coefficients.txt'),z,fmt='%.17e')
print('SAVED',a.tag,flush=True)
