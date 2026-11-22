"""M70 item 1: summary of the exact cores (oddcore_q.py, evencore_q.py, evencore_q.py --compose): canonical sha256 of
the even core EC9 (5 equations), of the composed odd core N (6 x 6) and of the raw odd core; the primes dividing a
pivot or a removed integer content (bad primes of the reductions: outside them the cores reduce correctly mod p);
the pivots as guards. usage: cores_summary.py"""
import os, pickle, hashlib, json
from sympy import factorint
TMP = os.environ.get('M70_TMP', '/tmp')
HERE = os.path.dirname(os.path.abspath(__file__))


def h_of(obj):
    h = hashlib.sha256()
    def rec(o):
        if isinstance(o, dict):
            for k in sorted(o, key=repr):
                h.update(repr(k).encode()); rec(o[k])
        elif isinstance(o, (list, tuple)):
            h.update(b'['); [rec(x) for x in o]; h.update(b']')
        else:
            h.update(repr(int(o) if not isinstance(o, str) else o).encode())
    rec(obj)
    return h.hexdigest()


O = pickle.load(open(os.path.join(TMP, 'oddcore_q.pkl'), 'rb'))
E = pickle.load(open(os.path.join(TMP, 'evencore_q.pkl'), 'rb'))
Nc = pickle.load(open(os.path.join(TMP, 'Ncore_q.pkl'), 'rb'))
bad = set()
for e in O['log']:
    bad |= set(factorint(abs(e['pivot_coeff'])))
    for (k, g, m) in e['contents']:
        bad |= set(factorint(abs(g)))
print('odd reduction: pivot integers %s' % [e['pivot_coeff'] for e in O['log']])
print('odd reduction: primes in pivots or removed integer contents: %s' % sorted(bad))
bad_e = set()
for e in E['log']:
    bad_e |= set(factorint(abs(e['pivot'])))
    for c in e.get('int_contents', []):
        bad_e |= set(factorint(abs(c)))
for (a, b, (cc, c)) in Nc['row_scales']:
    bad_e |= set(factorint(abs(int(a)))) | set(factorint(abs(int(cc))))
print('even reduction: pivots %s' % [(e['var'], e['pivot'], e['pivot_exp_hgs']) for e in E['log']])
print('even reduction and composition: primes in pivots, removed integer contents, row scales of N: %s' % sorted(bad_e))
print('row scales of the composed N (integer, (h,g,s) exponents, removed monomial content): %s' % [(int(a), b, c) for (a, b, (cc, c)) in [(x[0], x[1], x[2]) for x in Nc['row_scales']]])
print('sha256 even core EC9 (5 equations):', h_of(E['core']))
print('sha256 odd core N before substitution:', h_of(O['N']))
print('sha256 composed N (in the 5 core unknowns):', h_of(Nc['N']))
json.dump(dict(odd_pivots=[(e['col'], e['pivot_coeff'], e['pivot_exp_hgs']) for e in O['log']],
               even_pivots=[(e['var'], e['pivot'], e['pivot_exp_hgs']) for e in E['log']],
               bad_primes_odd=sorted(int(x) for x in bad), bad_primes_even_pivots=sorted(int(x) for x in bad_e),
               sha_EC9=h_of(E['core']), sha_N=h_of(Nc['N'])), open(os.path.join(HERE, 'runs', 'cores_summary.json'), 'w'), indent=1)
