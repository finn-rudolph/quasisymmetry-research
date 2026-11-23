"""Degree profile of CORE10's 19 polynomials (read-only use of swarm/M46/m46lib.py and its cache)."""
import sys, os
sys.path.insert(0, 'swarm/M46')
import m46lib as L
core = L.load_core('stage10')
X = L.X
print('idx terms(x-monos) nterms  deg_x(total)  wdeg(2,4,1,3,2)  per-variable max deg (s1v,s2v,nr2,nr3,ni2)  pardeg(max total)  pardeg per (h0,g0,s0)')
for i, q in enumerate(core):
    nx = len(q)
    nt = sum(len(cp) for cp in q.values())
    dx = max(sum(e) for e in q)
    wd = max(L.bdeg(e) for e in q)
    per = [max(e[j] for e in q) for j in range(5)]
    pd = max(sum(a) for cp in q.values() for a in cp)
    pper = [max(a[j] for cp in q.values() for a in cp) for j in range(3)]
    print(i, nx, nt, dx, wd, per, pd, pper)
