"""Composition of a bifurcation-seed file: |mode-n part of x_k| and beta_k per order (v normalised by the axis
radial cos coefficient = 1), main constants, and Q from the file.  usage: vcomp.py file.pkl [file2 ...]"""
import sys, pickle, numpy as np, jax, jax.numpy as jnp
from naetools import load_axi, Modes
for fn in sys.argv[1:]:
    raw = pickle.load(open(fn, 'rb')); N, n = raw['N'], raw['n']
    pa, p0 = load_axi(raw['z0'], N)
    M1 = Modes(pa, N, n, 1)
    ic1, is1 = M1.axis_index(1, 0, 1), M1.axis_index(1, 0, 2)
    g1 = np.array([i for i in M1.geo(1) if i not in (ic1, is1)])
    V = np.zeros(len(M1.zq0)); V[g1] = raw['v']; V[ic1] = 1.0
    q = M1.unr(jnp.array(V))
    xs = " ".join("%.1f" % float(jnp.linalg.norm(a[:, 1:])) for a in q['x'])
    bs = " ".join("%.1f" % float(jnp.linalg.norm(a[:, 1:])) for a in q['beta'])
    z = raw['z0']
    print("%s: Q %s | v: x_k %s | beta_k %s" % (fn.split('/')[-1], raw.get('Q', '-'), xs, bs))
    print("   iota %s G %s I %s pp %s B1 %s B2 %s" % (np.round(z['iota'], 3), np.round(z['G'], 3), np.round(z['I'], 3), np.round(z['pp'], 3), np.round(z['B'][0][:, 0], 3), np.round(z['B'][1][:, 0], 3)))
    print("   B3 %s B4 %s B5 %s" % (np.round(z['B'][2][:, 0], 3), np.round(z['B'][3][:, 0], 3), np.round(z['B'][4][:, 0], 3) if len(z['B']) > 4 else '-'))
