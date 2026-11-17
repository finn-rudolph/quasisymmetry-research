import sys, os, time
sys.set_int_max_str_digits(0)
sys.path.insert(0, 'swarm/M31')
from iib_cert import *
S = SLP(os.path.join(RUNS, 'iib_A_L10.json'), ['h0', 's1v'], extra_names=['tt'])
order = ['s2v', 'ni3', 's3v', 'ni4', 'nr4', 's4v', 'ni5', 'nr5', 's5v', 'ni6', 'nr6', 's6v', 'ni7', 'nr7']
active, pivots = linear_elim(S, list(range(S.nraw)), order, verbose=False)
print('line D: %d conditions, terms %s' % (len(active), sorted(len(S.el[k]) for k in active)))
# eliminate a3, a4, a5, a6 with pivots in Q[h0, s1v] (s1 is a guard for the target s1)
act2, piv2 = linear_elim(S, active, ['a3v', 'a4v', 'a5v', 'a6v'], pars=('h0', 's1v'))
print('after a3..a6: %d elements; terms %s' % (len(act2), [len(S.el[k]) for k in act2]))
for k in act2:
    f = S.el[k]
    print('   %d terms, degrees %s' % (len(f), {nm: dd for nm, dd in zip(S.names, f.degrees()) if dd}))
polys = [S.el[k] for k in act2]
import pickle
pickle.dump([str(f) for f in polys], open(os.path.join(RUNS, 'tmp_D1.pkl'), 'wb'))
