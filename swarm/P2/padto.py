"""Pad a saved solution to a larger number of toroidal modes: python padto.py <in.pkl> <nfp> <nf_new> <out.pkl>"""
import sys, pickle, numpy as np, jax.numpy as jnp
from nae import NAE, pad
raw = pickle.load(open(sys.argv[1], 'rb'))
p = {k: ([jnp.array(a) for a in v] if isinstance(v, list) else jnp.array(v)) for k, v in raw.items()}
prob = NAE(len(raw['x']) - 1, int(sys.argv[3]), nfp=int(sys.argv[2]))
q = pad(p, prob)
pickle.dump({k: (np.array(v) if not isinstance(v, list) else [np.array(a) for a in v]) for k, v in q.items()}, open(sys.argv[4], 'wb'))
print("padded to nf", sys.argv[3])
