"""Referee: transform of the torus as seen by jet_indep.build (pitch of the rescaled B), to check the b used.
usage: jet_indep_iota.py sol psi0 E F0 | ff s0 beta"""
import sys
import numpy as np
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import jet_indep as J

kind = sys.argv[1]
if kind == 'sol':
    psi0, E, F0 = map(float, sys.argv[2:5]); pars = (E, F0)
else:
    psi0, beta = map(float, sys.argv[2:4]); pars = (beta,)
# rebuild the pieces needed: call build with tiny M and read geometry, then recompute pitch exactly as build does
A, chk, geo = J.build(kind, pars, 2, 2, 1, psi0)
Rs, D = geo['Rs'], geo['D']
h = 2 * psi0
if kind == 'sol':
    F = pars[1] * np.ones_like(Rs[0])
else:
    alpha = 2.404825557695773; lam = np.sqrt(alpha**2 + pars[0]**2)
    from scipy.special import j1
    psimax = j1(alpha)
    F = lam * (psimax - psi0) * np.ones_like(Rs[0])
pitch = F * D[0] / (h * Rs[0])        # dphi/dtheta = B^phi/B^theta (absolute value)
q = np.mean(np.abs(pitch))
print(f"{kind} {pars} psi0={psi0}: iota = {1/q:.6f}  (pitch sign constant: {np.all(pitch > 0) or np.all(pitch < 0)})")
