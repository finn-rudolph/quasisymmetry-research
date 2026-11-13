"""Where does the residual of a saved near-solution live in toroidal Fourier space?  Resolved modes (|k| <= nf)
would indicate a genuine obstruction; unresolved modes (|k| > nf) indicate Fourier truncation only."""
import sys, pickle, numpy as np, jax.numpy as jnp
from nae import NAE
nfp = int(sys.argv[1])
for fn, nf in zip(sys.argv[2::2], sys.argv[3::2]):
    nf = int(nf)
    raw = pickle.load(open(fn, 'rb'))
    p = {k: ([jnp.array(a) for a in v] if isinstance(v, list) else jnp.array(v)) for k, v in raw.items()}
    prob = NAE(len(raw['x']) - 1, nf, nfp=nfp)
    parts = prob.residual_parts(p)
    lo = hi = 0.0; per = {}
    for key, lst in parts.items():
        for o, a in enumerate(lst):
            c = np.fft.rfft(np.array(a), axis=1) / a.shape[1]
            e = np.sum(np.abs(c) ** 2, axis=0); e[1:] *= 2
            lo += e[:nf + 1].sum() / a.shape[0]; hi += e[nf + 1:].sum() / a.shape[0]
            per["%s[%d]" % (key, o)] = np.sqrt(e.sum() / a.shape[0])
    top = sorted(per.items(), key=lambda kv: -kv[1])[:4]
    print("%s: rms %.2e  resolved-mode part %.2e  unresolved part %.2e  largest: %s" % (
        fn.split('/')[-1], np.sqrt(lo + hi), np.sqrt(lo), np.sqrt(hi), ", ".join("%s %.1e" % kv for kv in top)))
