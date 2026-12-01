"""Are helices (kappa, tau constant, tau != 0; m' = 2 tau/kappa^2, w = 1) solutions of the limit system?
Exact: substitute l_j = 0, t_0 = tau, t_j = 0 (j >= 1), k = kappa; m is a free (linear) variable.
Run: swarm/sw run X59 swarm/X59/brief/helix.py"""
import os, sys, pickle
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, '..', '..', 'M126', 'lane', 'code')))
import dalg
from dalg import P
from fractions import Fraction as Fr
G = {k: P(v) for k, v in pickle.load(open(os.path.join(HERE, 'limit_system_log.pkl'), 'rb')).items()}
dalg.INV_PAIRS[:] = [('k', 'ki')]
V = P.var
sub = {'w': P.const(1)}
for j in range(10):
    sub[f'l{j}'] = P()
    sub[f't{j}'] = V('tau') if j == 0 else P()
for nm in ('E1', 'E2', 'E3'):
    q = G[nm].subs(sub)
    # m varies along a helix: every coefficient of m^j must vanish
    for part in (0, 1):
        qq = q.coeff('I', part)
        if qq.is_zero():
            continue
        for j in range(5):
            cf = qq.coeff('m', j)
            if not cf.is_zero():
                print(nm, ('re', 'im')[part], 'm^%d:' % j, cf)
