# Last updated 2026-11-19 09:00 by M53
"""At a slice h = h0 mod p: which unknowns k_j satisfy 1 in (I, T*k_j - 1) (radical membership), for an msolve file
written by ax0_par53.py (last row = the target row, dropped).  usage: which_vanish.py file.ms h0"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from singrun import run
f, h0 = sys.argv[1], sys.argv[2]
L = open(f).read().split('\n')
vs = L[0].strip().split(','); p = int(L[1])
rows = '\n'.join(L[2:]).strip().rstrip(',').split(',\n')
base = rows[:-1]
unk = [v for v in vs if v.startswith('k')]
s = ['ring r = %d, (%s), dp;' % (p, ','.join(vs)), 'option(redSB);', 'ideal I = %s, h-(%s);' % (',\n'.join(base), h0),
     'ideal G = std(I); print("BASE " + string(size(G)));', 'ideal J;']
for k in unk:
    s.append('J = std(I + ideal(T*%s-1)); print("VAR %s " + string(J[1]));' % (k, k))
s.append('quit;')
out = f + '.vanish.sing'
open(out, 'w').write('\n'.join(s) + '\n')
rc, el, peak, why = run(out, out + '.out', 300, 2.5)
print(open(out + '.out').read()); print('rc', rc, '%.1f s' % el, why or '')
