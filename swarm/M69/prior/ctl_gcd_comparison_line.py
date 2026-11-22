"""M69 prior-art control: on X38's comparison line (h, g, s) = (3, -7 + 2t, 2 + 11t), do the unpruned degasc and
degasc_r7 line denominators (X38 runs/D_l11_best_degasc.txt, runs/D_l11_third.txt, P = 2147483647) share the two
roots of the conic F = 48 g s - (g - 24)(g + 42) restricted to the line?  Pairwise gcds of all three orders.
usage: python swarm/M69/prior/ctl_gcd_comparison_line.py
"""
import sys
from flint import nmod_poly
sys.path.insert(0, 'swarm/M69/prior')
from m69util import load_den, report_gcd

P = 2147483647
A = load_den('swarm/X38/runs/D_l11_best_degasc.txt', P)
B = load_den('swarm/X38/runs/D_l11_best_degasc_rev.txt', P)
C = load_den('swarm/X38/runs/D_l11_third.txt', P)
line = ((3, 0), (-7, 2), (2, 11))
for name, X, Y in (('degasc, degasc_r7', A, C), ('degasc, degasc_rev', A, B), ('degasc_rev, degasc_r7', B, C)):
    report_gcd(name, X, Y, line, P)
