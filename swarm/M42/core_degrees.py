import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m42lib import *
sym = load_sym()
for i, q in enumerate(sym):
    degs = [max(e[k] for e in q) for k in range(5)]
    pdeg = max(sum(a) for cp in q.values() for a in cp)
    print('poly %d: x-monomials %d, tdeg_x %d, deg per var %s %s, max param tdeg %d' % (i, len(q), max(sum(e) for e in q), X, degs, pdeg))
