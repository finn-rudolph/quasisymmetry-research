import sympy as sp, pickle
from dp import *
d = pickle.load(open('swarm/M20/runs/nf_split.pkl', 'rb'))
short = {}
def nm(s):
    name, ix = idx(s)
    if name == 'F':
        return sp.Symbol('F' + ('_' if sum(ix) else '') + 'x'*ix[0] + 't'*ix[1])
    return sp.Symbol(name + ('_' if sum(ix) else '') + 'x'*ix[0] + 'c'*ix[1] + 't'*ix[2])
def sh(e):
    return e.xreplace({s: nm(s) for s in e.free_symbols})
for k in ['Rpp_r', 'pcc', 'mcc']:
    e = d[k]
    n, de = sp.fraction(sp.together(e))
    n = sp.expand(n)
    print(k, ': den =', sh(sp.factor(de)), '; terms', len(sp.Add.make_args(n)))
    print('   num =', sh(sp.collect(n, [P(0,1,0), M(0,1,0)])) if k != 'Rpp_r' else sh(n))
