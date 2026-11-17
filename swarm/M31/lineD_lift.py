"""Line D of (ii-b) (g0 = -16 h0), target s1: Singular liftstd over Q(h0) of the minimal subset {E1, E2, F3, F4, F5} with a
Rabinowitsch variable for s1.  Writes the Singular script and (if it finishes) the cofactors.
usage: lineD_lift.py <order tag: A|B> ; then run the printed Singular command in the background"""
import sys, os
sys.set_int_max_str_digits(0)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from iib_cert import *
S = SLP(os.path.join(RUNS, 'iib_A_L10.json'), ['h0', 's1v'], extra_names=['tt'])
order = ['s2v', 'ni3', 's3v', 'ni4', 'nr4', 's4v', 'ni5', 'nr5', 's5v', 'ni6', 'nr6', 's6v', 'ni7', 'nr7']
active, pivots = linear_elim(S, list(range(S.nraw)), order, verbose=False)
act2, piv2 = linear_elim(S, active, ['a3v', 'a4v', 'a5v', 'a6v'], pars=('h0', 's1v'), verbose=False)
info = sorted((S.stage[k], len(S.el[k]), S.deg(S.el[k], 'a2v'), k) for k in act2)
want = [(9, 18, 2), (9, 37, 2), (9, 57, 3), (10, 59, 3), (10, 98, 3)]
ks = []
for w in want:
    for t in info:
        if t[:3] == w and t[3] not in ks:
            ks.append(t[3]); break
assert len(ks) == 5, ks
polys = [str(S.el[k]) for k in ks]
tag = sys.argv[1]
vo = {'A': 'tt,a2v,nr3,s1v', 'B': 'tt,s1v,nr3,a2v', 'C': 'a2v,nr3,s1v,tt'}[tag]
pref = os.path.join(RUNS, 'lineD_%s' % tag)
with open(pref + '.sing', 'w') as fh:
    fh.write('ring r = (0,h0), (%s), dp;\noption(redSB);\n' % vo)
    fh.write('ideal I = %s,\n1 - tt*s1v;\n' % ',\n'.join(polys))
    fh.write('matrix T;\nint t0 = rtimer;\nideal G = liftstd(I, T);\nprint("LIFTSTD DONE " + string(rtimer - t0) + " s; size " + string(size(G)));\n')
    fh.write('int i; int k = 0;\nfor (i = 1; i <= ncols(G); i++) { if (deg(G[i]) == 0) { k = i; } }\nif (k == 0) { print("NOT UNIT"); quit; }\n')
    fh.write('link l = "w:%s.cof";\nwrite(l, string(G[k]));\nfor (i = 1; i <= nrows(T); i++) { write(l, string(T[i, k])); }\nclose(l);\nprint("COFACTORS WRITTEN");\nquit;\n' % os.path.basename(pref))
import pickle
pickle.dump(dict(ks=ks, polys=polys, order=vo), open(pref + '.pkl', 'wb'))
print('written %s.sing; elements %s' % (pref, ks))
