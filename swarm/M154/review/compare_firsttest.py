"""Referee: compare the own reduced wall system (wall_reduce_own.py) with the first test's wall_h0_polys.txt.
Comparison only, after the own derivation; nothing of the first test is used in the own eliminations."""
import pickle
import sympy as sp
b, l, p = sp.symbols('b l p')
R = {k: sp.sympify(v) for k, v in pickle.load(open('scratch/M154review/wall_reduced_h0.pkl', 'rb')).items()}
T = {}
for ln in open('swarm/M154/brief/wall_h0_polys.txt').read().splitlines():
    nm, nu, de = ln.split('|')
    T[nm] = sp.sympify(nu) / sp.sympify(de)
for mine, theirs in (('N', 'N'), ('J', 'J'), ('f', 'f')):
    print(mine, 'ratio own / first test:', sp.factor(sp.cancel(R[mine] / T[theirs])))
print('El: own U + l vs first test El:', sp.cancel(R['U'] + l - T['El']) == 0)
print('Ep: own V + p vs first test Ep:', sp.cancel(R['V'] + p - T['Ep']) == 0)
