"""Toroidal Fourier split of the residual of a saved near-solution, harmonic by harmonic (rms per harmonic j,
all equations), evaluated on a finer phi grid.  usage: resmodes2.py nfp file nf"""
import sys, pickle, numpy as np, jax.numpy as jnp
from nae import NAE
nfp = int(sys.argv[1]); fn = sys.argv[2]; nf = int(sys.argv[3])
raw = pickle.load(open(fn, 'rb'))
p = {k: ([jnp.array(a) for a in v] if isinstance(v, list) else jnp.array(v)) for k, v in raw.items()}
prob = NAE(len(raw['x']) - 1, nf, nfp=nfp, nphi=8 * nf + 5)
parts = prob.residual_parts(p)
e = 0.0
for key, lst in parts.items():
    for a in lst:
        c = np.fft.rfft(np.array(a), axis=1) / a.shape[1]
        ee = np.sum(np.abs(c) ** 2, axis=0); ee[1:] *= 2
        e = e + ee / a.shape[0]
print("%s nf %d: rms %.2e | by harmonic j=0..: %s" % (fn.split('/')[-1], nf, np.sqrt(e.sum()), " ".join("%.0e" % v for v in np.sqrt(e[:2 * nf + 3]))))
