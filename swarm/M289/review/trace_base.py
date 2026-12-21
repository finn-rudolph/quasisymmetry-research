"""Check of the twist evaluation in trace.py on tori of revolution of decreasing minor radius.

For eps = 0 the trace is rotation invariant and its curl-free extension is an axisymmetric vacuum field around
a current-carrying core. As r0/R0 -> 0 such a field is G grad(phi) plus the field of a line current, for which
iota is proportional to 1/psi, psi = G (R0 - sqrt(R0^2 - r0^2)) the toroidal flux / 2 pi. So
T(0) psi / iota -> 1 (label increasing inward, as in trace.py), with corrections of relative order (r0/R0)^2.

Usage: swarm/sw run M289 swarm/M289/trace_base.py
"""
import sys
import numpy as np
sys.path.insert(0, 'swarm/M289')
import trace as T

ok = True
prev = None
print("%6s %14s %14s %12s" % ("r0", "T(0)", "iota/psi", "ratio - 1"))
for r0 in (0.3, 0.2, 0.1, 0.05):
    T.r0 = r0
    u, modes, nrm = T.solve(0.0, 24, verbose=False, Nn=1)
    d = T.diagnostics(u, modes, 0.0, 192, 8)
    T0 = -2 * d['GI'] * d['a2']
    psi = T.R0 - np.sqrt(T.R0**2 - r0**2)
    ratio = T0 * psi / T.iota
    print("%6.2f %14.8f %14.8f %12.3e   (residual %.1e)" % (r0, T0, T.iota / psi, ratio - 1, d['res']))
    if prev is not None and not abs(ratio - 1) < abs(prev):
        ok = False
    prev = ratio - 1
ok = ok and abs(prev) < 2e-3
print("PASS" if ok else "FAIL")
sys.exit(0 if ok else 3)
