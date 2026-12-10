"""X116 brief: which survivor pieces of a fan (M4 charts xz, z; chart A, Ax0, Az0) (frozen rows) meet the region m <= 0, lam > 0, and their Lin top.

A piece is {p0 + M z : al.z + be > 0}; with the region constraints this is an LP feasibility question (strict
inequalities replaced by >= eps, eps = 1e-4 against HiGHS tolerances; a screen, exact cases are printed with their data for inspection).
usage: m4_region_lp.py RUN.json
"""
import json
import sys
from fractions import Fraction as Fr

import numpy as np
from scipy.optimize import linprog


def lin_top(sig):
    tops = set()
    for kk in sig['Lin']:
        if kk[3] == 1:
            tops.add('c')
        elif kk[4] == 1:
            tops.add('d')
        elif kk[2] == 1:
            tops.add('l')
        elif kk[1] == 1:
            tops.add('x')
    return tops


def main():
    run = json.load(open(sys.argv[1]))
    chart = run['chart']
    names = {'xz': ['m', 'lam', 'gam', 'eps'], 'z': ['lam', 'gam', 'eps'], 'A': ['m', 'lam', 'w'],
             'Ax0': ['lam', 'w'], 'Az0': ['m', 'lam']}[chart]
    n = len(names)
    eps = 1e-4
    for s in run['survivors']:
        k = s['dim']
        p0 = np.array([float(Fr(v)) for v in s['p0']])
        M = np.array([[float(Fr(v)) for v in row] for row in s['dirs']]).T if k else np.zeros((n, 0))
        A_ub, b_ub = [], []
        for al, be in s['ineqs']:
            al = np.array([float(Fr(a)) for a in al])
            A_ub.append(-al)
            b_ub.append(float(Fr(be)) - eps)
        # region: lam > 0, m <= 0
        il = names.index('lam')
        A_ub.append(-M[il] if k else np.zeros(0))
        b_ub.append(p0[il] - eps)
        if 'm' in names:
            im = names.index('m')
            A_ub.append(M[im] if k else np.zeros(0))
            b_ub.append(-p0[im])
        if k == 0:
            feas = all(b >= 0 for b in b_ub)
        else:
            res = linprog(np.zeros(k), A_ub=np.array(A_ub), b_ub=np.array(b_ub), bounds=[(None, None)] * k,
                          method='highs')
            feas = res.status == 0
        tops = lin_top(s['sig']) if 'Lin' in s['sig'] else {'(chart A: no Lin)'}
        if feas:
            tag = 'cross-chart (Lin top {c,d})' if tops == {'c', 'd'} else 'MUST BE CELL (ii)'
            print('meets region:', s['point'], 'dim', k, 'Lin top', sorted(tops), '->', tag)


if __name__ == '__main__':
    main()
