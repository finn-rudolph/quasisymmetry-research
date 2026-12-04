"""Pencil inclusion ker M(t) in ker P (axis_spectrum.md) on special round fluxes: exactly quadratic
s = (x^2+y^2)/2 (straight isotropic separatrices), s = (x^2+y^2)(1+x)/2, s = (x^2+y^2)/2 + y^3, and a
non-round s = (x^2+2y^2)/2; n = 9, two random t and t = 0, +-i."""
import sys, json
sys.path.insert(0, 'swarm/X79/review/modes')
import numpy as np
import pencil_check as pc
cases = {'quadratic round': {(2, 0): pc.p // 2 + 1, (0, 2): pc.p // 2 + 1},
         'round times (1+x)': {(2, 0): pc.p // 2 + 1, (0, 2): pc.p // 2 + 1, (3, 0): pc.p // 2 + 1, (1, 2): pc.p // 2 + 1},
         'round + y^3': {(2, 0): pc.p // 2 + 1, (0, 2): pc.p // 2 + 1, (0, 3): 1},
         'quadratic nonround': {(2, 0): pc.p // 2 + 1, (0, 2): 1}}
for name, sv in cases.items():
    out = dict(case=name)
    for tn, t in (('rand1', 12345), ('rand2', 777), ('0', 0), ('i', pc.I_), ('-i', pc.p - pc.I_)):
        M, P = pc.build(sv, 9, t)
        r1 = pc.rk(M); r2 = pc.rk(np.vstack([M, P]))
        out[tn] = r2 - r1
    print(json.dumps(out), flush=True)
