import sys, numpy as np
sys.path.insert(0, sys.argv[1])
from r4_mod import Model
w = np.array(eval(sys.argv[2])); K = int(sys.argv[3])
model = Model(65537, 64, False, 'quotient'); names = model.names
num, den = model.num0, model.den0
gens = []
for k in range(1, K+1):
    num, den = model.prolong(num, den)
    E = np.array(num.monoms(), dtype=np.int64); C = [int(c) for c in num.coeffs()]
    v = E @ w; sel = np.nonzero(v == v.min())[0]
    Es = E[sel]; Es = Es - Es.min(axis=0)
    gens.append('+'.join('%d*%s' % (C[i], '*'.join('%s^%d' % (s, e) for s, e in zip(names, ex) if e) or '1') for i, ex in zip(sel, Es)))
print('ring r=65537,(%s,z),dp;' % ','.join(names))
print('ideal I=%s;' % ',\n'.join(gens))
print('I;')
