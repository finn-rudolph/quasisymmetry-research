"""Probe: does projecting each Gauss step propagator onto SO(3) (polar factor) reduce the error? Helix, exact
reference. Answer (runs/projection_probe.txt): no; the orthogonality defect of the product grows ~N u from the
products and overestimates the true rotation error ~10-100x. Run: swarm/M178/run.sh swarm/M178/projection_probe.py
"""
import math, numpy as np, sys
sys.path.insert(0, 'swarm/M178')
from closure import step_motions, compose, rotation_angle_axis
from test_closure import helix_exact
def polar(P):
    U, S, Vt = np.linalg.svd(P); return U @ Vt
for k, tau, turns, N in ((1.0, 1.0, 3, 300), (1.0, 1.0, 30, 3000), (1.0, 0.3, 30, 4000)):
    w = math.hypot(k, tau); L = turns * 2*math.pi/w
    Me, Xe = helix_exact(k, tau, L)
    P, q, _, _ = step_motions(k, tau, 1.0, 0.0, L, N, 6)
    for name, PP in (('raw', P), ('proj', polar(P))):
        M, X = compose(PP, q)
        print(turns, N, name, 'pos err/L %.1e' % (np.linalg.norm(X-Xe)/L), 'rot err %.1e' % rotation_angle_axis(Me.T@M)[0],
              'orth %.1e' % np.linalg.norm(M@M.T-np.eye(3)), 'step orth %.1e' % np.max(np.linalg.norm(PP@np.swapaxes(PP,1,2)-np.eye(3),axis=(1,2))))
