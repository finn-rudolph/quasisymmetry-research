"""M45: describe a stored kernel element (runs/kernel_*.json) and the Floquet multipliers of M_k(s).

Usage:  swarm/sw run M45 swarm/M45/describe.py kernel swarm/M45/runs/kernel_<tag>.json
        swarm/sw run M45 swarm/M45/describe.py mult <s> <kmax> [c]
"""
import sys
import json
import numpy as np
import sympy as sp
sys.path.insert(0, 'swarm/M45')
import regular as rg

if sys.argv[1] == 'kernel':
    d = json.load(open(sys.argv[2]))
    kv, c, s = d['k'], float(sp.Rational(d['c'])), float(d['s'])
    cf = [{int(n): complex(float(a), float(b)) for n, (a, b) in comp.items()} for comp in d['f']]
    cg = [{int(n): complex(float(a), float(b)) for n, (a, b) in comp.items()} for comp in d['g']]
    print(f"kernel element: k = {kv}, c = {d['c']}, s = {s:.15f}; trig coefficients |c_n| of f_R, f_phi, f_z (tau = ellipse angle)")
    for n in range(-6, 7):
        print(f'  n = {n:+d}: ' + '  '.join(f'{abs(co[n]):.3e}' for co in cf) + '   g: ' + '  '.join(f'{abs(co[n]):.3e}' for co in cg))
    taus = np.linspace(0, 2 * np.pi, 400, endpoint=False)
    ev = lambda co, t: sum(v * np.exp(1j * n * t) for n, v in co.items())
    f = np.array([[ev(co, t) for t in taus] for co in cf])
    Rv, zv, td = rg.curve_point(s, c, taus)
    pR, pz = 4 * Rv * (Rv ** 2 - 1) + 2 * c * Rv * zv ** 2, 2 * c * Rv ** 2 * zv
    nrm = np.sqrt(pR ** 2 + pz ** 2)
    xin = (f[0] * pR + f[2] * pz) / nrm                 # normal displacement
    xit = (f[0] * pz - f[2] * pR) / nrm                 # poloidal tangential displacement
    print(f'  max |v_normal| = {np.max(np.abs(xin)):.4f}, max |v_poloidal-tangential| = {np.max(np.abs(xit)):.4f}, '
          f'max |v_phi| = {np.max(np.abs(f[1])):.4f}  (normalisation max |f_j| = 1)')
    print(f'  L2 norms: normal {np.sqrt(np.mean(np.abs(xin)**2)):.4f}, pol.-tangential {np.sqrt(np.mean(np.abs(xit)**2)):.4f}, '
          f'toroidal {np.sqrt(np.mean(np.abs(f[1])**2)):.4f}')
    print(f'  torus: R in [{Rv.min():.4f}, {Rv.max():.4f}], |z| <= {np.abs(zv).max():.4f}')
else:
    s = float(sp.Rational(sys.argv[2])); kmax = int(sys.argv[3])
    c = float(sp.Rational(sys.argv[4])) if len(sys.argv) > 4 else 2.0
    q = float(rg.q_factor(s, c))
    print(f's = {s}, c = {c}, q = {q:.6f}: Floquet multipliers of M_k (moduli; phases/2pi of the unimodular ones) and min |lambda - 1|')
    for kv in range(2, kmax + 1):
        M, _ = rg.monodromy(s, kv, c, rtol=1e-13, atol=1e-14)
        ev = np.linalg.eigvals(M)
        uni = [e for e in ev if abs(abs(e) - 1) < 1e-6]
        hyp = sorted(abs(e) for e in ev if abs(abs(e) - 1) >= 1e-6)
        print(f'  k = {kv}: moduli off the circle: ' + ' '.join(f'{x:.3e}' for x in hyp) + ' | unimodular phases/2pi: ' +
              ' '.join(f'{np.angle(e) / (2 * np.pi):+.4f}' for e in uni) + f' | min |lambda - 1| = {min(abs(e - 1) for e in ev):.3e}'
              f' | smin(M - 1) = {np.linalg.svd(M - np.eye(5), compute_uv=False)[-1]:.2e}')
