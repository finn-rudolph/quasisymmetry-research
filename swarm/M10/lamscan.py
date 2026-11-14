"""Floor of the SS bordered system of P_N with the first-order data lambda = (etabar, iota0, p'(0)) held at grid values
(penalty rows, weight 1e4): g(lambda) = min |F| over all other data.  B_N^SS lies over {g = 0}.
usage: lamscan.py start.pkl N etabar 'iota0 list' 'pp0 list' out.txt [maxit]"""
import sys, pickle, numpy as np, jax, jax.numpy as jnp
from jax.flatten_util import ravel_pytree
from m10tools import Bif, lm, pad
fn, N, eb = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
iotas = [float(x) for x in sys.argv[4].split()]; pps = [float(x) for x in sys.argv[5].split()]
maxit = int(sys.argv[7]) if len(sys.argv) > 7 else 25
raw = pickle.load(open(fn, 'rb')); n = raw['n']
b = Bif(raw['z0'], N, n, sym=True, free_pp=True)
vf = np.array(raw['v_sym']); na = b.na
lab = jax.tree_util.tree_map(lambda a: np.zeros(a.shape), b.pa.zeros())
lab['iota'][0] = 1; lab['pp'][0] = 2; lab['B'][0][0, 0] = 3
mk = np.array(ravel_pytree(b.pa.mask())[0]) > 0.5
L = np.array(ravel_pytree(lab)[0])[mk]
ii, ip, ie = [int(np.nonzero(L == k)[0][0]) for k in (1, 2, 3)]
kap = 1e4
w0 = np.concatenate([b.za0, vf])
out = open(sys.argv[6], 'w')
row_start = w0.copy()
for io in iotas:
    w = row_start.copy()
    for k, pp in enumerate(pps):
        tgt = np.array([io, pp, eb])
        def F(w):
            f = b.cons(w[:na], w[na:])
            return np.concatenate([f, kap * (w[[ii, ip, ie]] - tgt)])
        def Jf(w):
            J = b.cons_jac(w[:na], w[na:]); P = np.zeros((3, len(w))); P[[0, 1, 2], [ii, ip, ie]] = kap
            return np.concatenate([J, P], 0)
        w[[ii, ip, ie]] = tgt
        w, nr = lm(F, Jf, w, maxit=maxit, tol=1e-12, verbose=False)
        fb = np.linalg.norm(b.cons(w[:na], w[na:]))
        line = "etabar %.3f iota0 %.3f pp0 %.3f : floor |F| %.3e  (|v| %.1f)" % (eb, io, pp, fb, np.linalg.norm(w[na:]))
        print(line, flush=True); out.write(line + "\n"); out.flush()
        if k == 0: row_start = w.copy()
