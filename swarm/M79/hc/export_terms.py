"""M79: export the 41 base polynomials of E_T's kernel form (EC9: 5, N_ij: 36, from M70's cores, as in etfast.py) as
integer term lists for the HomotopyContinuation.jl cross-check (hc_mono.jl), and the start point and known points.
Output: OUT/terms.txt (rows: k a1..a5 b_h b_g b_s coefficient; k = 0..4 EC9, k = 5 + 6 i + j N[i][j]),
OUT/start.txt (11 complex as re im pairs).  usage: export_terms.py TMP OUT"""
import sys, os, pickle
import numpy as np
tmp, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
E = pickle.load(open(os.path.join(tmp, 'evencore_q.pkl'), 'rb'))
NC = pickle.load(open(os.path.join(tmp, 'Ncore_q.pkl'), 'rb'))
names = E['names']
idx = [names.index(n) for n in ['e3_1', 'e3_2', 'e3_3', 'e4_2', 'e4_4', 'ph', 'pg', 'ps']]
polys = list(E['core']) + [NC['N'][i][j] for i in range(6) for j in range(6)]
n = 0
with open(os.path.join(out, 'terms.txt'), 'w') as f:
    for k, d in enumerate(polys):
        for m, c in d.items():
            assert all(m[i] == 0 for i in range(len(m)) if i not in idx)
            assert abs(int(c)) < 2 ** 53
            f.write('%d %s %d\n' % (k, ' '.join(str(m[i]) for i in idx), int(c)))
            n += 1
X0 = np.load(os.path.join(tmp, 'start_ET1.npy'))
np.savetxt(os.path.join(out, 'start.txt'), np.column_stack([X0.real, X0.imag]))
print('terms', n)
# start point of the auxiliary-variable form (hc_build_aux.jl): X0 and the 36 entries of N at X0, h = 1
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from etfast import ETFast
S = ETFast(tmp)
b = S.base(X0[:5], 1.0, X0[9], X0[10])
x47 = np.concatenate([X0, b['val'][5:]])
np.savetxt(os.path.join(out, 'start47.txt'), np.column_stack([x47.real, x47.imag]))
print('start47 written')
