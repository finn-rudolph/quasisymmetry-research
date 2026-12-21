#!/usr/bin/env python3
"""Referee check of NL2b §4 N2b: the four OrdinaryTable entries (QS/Lib/ClockCurveExclusionProfiles.lean:27-31)
at the rho = 3/4 signature (Delta, C0) = (-1/4, 1/16); prints table value minus C0, exact over Q.
usage: swarm/sw run M329 swarm/M329/review/ordinary34.py"""
from fractions import Fraction as F
D, C0 = F(-1, 4), F(1, 16)
d1 = 12*D + 7
rows = [d1 and (-d1**2/120 - d1/10 + F(13, 40)),
        (324*D**2 + 234*D + 79)/162,
        (4078668*D**2 - 6817602*D + 7244253)/F(2039334),
        (173712*D**2 - 1834833*D + 10436082)/F(86856)]
for i, v in enumerate(rows, 1):
    print(f'entry {i}: table C0 = {v}, minus 1/16 = {v - C0}, nonzero: {v != C0}')
# the existing SmallType signatures, as a control (no_ordinary is proved for them)
for (dd, cc) in [(F(0), F(1, 12)), (F(3, 2), F(7, 2)), (F(-1, 2), F(1, 6))]:
    d1 = 12*dd + 7
    t = [-d1**2/120 - d1/10 + F(13, 40), (324*dd**2 + 234*dd + 79)/162,
         (4078668*dd**2 - 6817602*dd + 7244253)/F(2039334), (173712*dd**2 - 1834833*dd + 10436082)/F(86856)]
    print('control', (str(dd), str(cc)), 'all nonzero:', all(x != cc for x in t))
# Divergent check (Coeff.profile, QS/Lib/ClockCurveExclusionFull.lean:66, with B = C21 = 0 and g = -(Delta + 1/2)/3):
g = -(D + F(1, 2))/3
need = (58*g**2 + 8*g + 1)/6
print(f'divergent: g = {g} (nonzero {g != 0}); C0 required {need}, signature C0 {C0}, miss {need - C0}')
