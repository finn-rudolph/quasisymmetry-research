"""Cluster job LD (generator): (AX)(ii-b) on the line 16 h0 + g0 = 0, nominal stage 10, target s1 = 0, exactly over Q.

Run from the repository root (python-flint only; 2 s):   python3 swarm/M31/cluster/lineD_gen.py
It rebuilds the raw conditions on the line over Q (swarm/M31/qexp.py), eliminates the s_j, n_j (pivots: powers of h0)
and a_3..a_6 (pivots h0^i s1^j; s1 is inverted for this target), takes the minimal subset {E1, E2, F3, F4, F5} of the 18
remaining polynomials in (a2, nr3, s1; h0) and writes two Singular scripts (two variable orders)
     swarm/M31/cluster/lineD_A.sing, swarm/M31/cluster/lineD_B.sing
that compute over Q(h0) a lift of 1 with respect to (E1, E2, F3, F4, F5, 1 - tt*s1v) and write every multiplier term as
"numerator|denominator|monomial" to swarm/M31/cluster/lineD_<tag>_<i>.terms.txt.  Prints EXPORTED <file>."""
import sys, os, json
sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import qexp
E = qexp.QEng(10, 'sym', '*-16', '0', n2zero=True, verbose=False)
for w in range(5, 11):
    E.solve_stage(w)
os.makedirs(os.path.join(HERE, '..', 'runs'), exist_ok=True)
raw = os.path.join(HERE, '..', 'runs', 'iib_A_L10.json')
E.dump(raw, extra=dict(h0='sym', g0='*-16', s0='0', n2zero=1))
from iib_cert import SLP, linear_elim
S = SLP(raw, ['h0', 's1v'], extra_names=['tt'])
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
assert len(ks) == 5, (ks, info)
polys = [str(S.el[k]) for k in ks]
json.dump(dict(vars=['a2v', 'nr3', 's1v', 'h0'], polys=polys), open(os.path.join(HERE, 'lineD_system.json'), 'w'))
print('EXPORTED swarm/M31/cluster/lineD_system.json  (5 polynomials, terms %s)' % [len(S.el[k]) for k in ks])
for tag, vo in (('A', 'tt,a2v,nr3,s1v'), ('B', 'tt,s1v,nr3,a2v')):
    path = os.path.join(HERE, 'lineD_%s.sing' % tag)
    with open(path, 'w') as fh:
        fh.write('ring r = (0,h0), (%s), dp;\nshort = 0;\n' % vo)
        fh.write('ideal I = %s,\n1 - tt*s1v;\n' % ',\n'.join(polys))
        fh.write('matrix T = lift(I, ideal(1));\nint i; poly p; string line;\n')
        fh.write('for (i = 1; i <= nrows(T); i++) { p = T[i, 1]; while (p != 0) { line = string(numerator(leadcoef(p))) + "|" + string(denominator(leadcoef(p))) + "|" + string(leadmonom(p)); '
                 'write("swarm/M31/cluster/lineD_%s_" + string(i) + ".terms.txt", line); p = p - lead(p); } }\n' % tag)
        fh.write('print("PARAMETER_LIFT_DONE");\nquit;\n')
    print('EXPORTED swarm/M31/cluster/lineD_%s.sing' % tag)
