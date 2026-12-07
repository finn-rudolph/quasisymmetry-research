"""M161 brief writer: support of R_0 and of D^j R_0 (j <= 3) at random rational-like constants (floating values,
only the supports are used): exponent ranges and X89 radial weights (t,c,d,a,u,v:1, e:2, inverses -1)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import chartnum as C
rng = np.random.default_rng(5)
consts = {k: complex(rng.uniform(0.3, 2.0)) for k in C.CONST}; consts["dl"] = 1.0
S = C.symbolic()
F = [C.P.collapse(f, consts) for f in S["field"]]
R = C.P.collapse(S["rows"]["R0_Xi"], consts)
W = np.array([1, 1, 1, 1, 1, 1, 2])


def D(p):
    acc = {}
    for e, c in zip(p.E, p.c):
        for j in range(7):
            if e[j] == 0:
                continue
            e2 = e.copy(); e2[j] -= 1
            for g, gc in zip(F[j].E, F[j].c):
                k = tuple(e2 + g)
                acc[k] = acc.get(k, 0) + c * e[j] * gc
    acc = {k: v for k, v in acc.items() if abs(v) > 1e-9 * max(1, abs(v))}
    return C.P(list(acc.keys()), list(acc.values()))


def info(name, p):
    E = p.E
    w = E @ W
    print(f"{name}: {len(E)} terms; exponents min {E.min(0)} max {E.max(0)}; radial weight in [{w.min()}, {w.max()}]", flush=True)


info("D_u", F[4]); info("D_e", F[6]); info("R0", R)
p = R
for j in range(1, 4):
    p = D(p); info(f"D^{j} R0", p)
