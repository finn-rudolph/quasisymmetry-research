"""M88: the gradings of a system (integer weight vectors making every polynomial weighted-homogeneous), and the top
forms in a given weighting. usage: grading.py p {ET0|control} [--line g0,s0,dg,ds] [--drop-guard 1]
Last updated 2026-11-25 09:25 by M88 (Claude Opus 5.5)"""
import sys, os, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import et0
from flint import fmpz_mat, fmpq_mat

ap = argparse.ArgumentParser()
ap.add_argument('p', type=int); ap.add_argument('system'); ap.add_argument('--line', default='')
a = ap.parse_args()
line = tuple(int(x) for x in a.line.split(',')) if a.line else None
R, vs, polys, used = et0.build(a.p, a.system, line)
rows = []
for f in polys[:-1]:            # without the guard
    ms = f.monoms()
    for m in ms[1:]:
        rows.append([x - y for x, y in zip(m, ms[0])])
import sympy
M = sympy.Matrix(rows)
ns = M.nullspace()
print('%d difference rows over %d variables %s; gradings (nullspace dim) %d' % (len(rows), len(vs), vs, len(ns)))
for v in ns:
    v = v * sympy.ilcm(*[x.q for x in v])
    print('  ', dict((n, int(x)) for n, x in zip(vs, v) if x != 0))
