"""Accuracy of the breaking residual vs RK4 step (NSTEP per field period) and transits, at a saved field."""
import sys, os, numpy as np
f = sys.argv[1]; ntr = sys.argv[2]
res = {}
for ns in sys.argv[3].split(","):
    os.environ["BZ_NSTEP"] = ns
    sys.argv = ["boz2.py", "precise_QA", "swarm/M5/neu_precise_QA_40x26_o0.18.npz", f, "10", "0.05,0.15,0.3", ntr, "0", "0", "0", "_t"]
    src = open("swarm/M5/boz2.py").read().split("iotas = [None] * len(ss)")[0]
    g = {}; exec(src, g)
    io = [None] * 3
    import jax.numpy as jnp
    S = np.array(g["trace_many"](jnp.array(g["x0s"]), jnp.array(g["cS"])))
    r, info = g["resid"](S, io)
    res[ns] = (S[:, ::int(ns) // 32], info, io)
    print(f"NSTEP {ns}: breaking/line " + " ".join("%.4e" % v for v in info) + " iota " + " ".join("%.10f" % v for v in io), flush=True)
k = list(res)
for a_, b_ in zip(k[:-1], k[1:]):
    print(f"max |B| sample difference NSTEP {a_} vs {b_}: {np.max(np.abs(res[a_][0] - res[b_][0])):.1e}")
