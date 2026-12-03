"""M138: content hash of a core60 pickle (prime, names, params, and each polynomial's terms sorted), independent of
dict order and pickle version.  usage: corehash.py CORE.pkl [EXPECTED_PREFIX]  (exit 1 on a mismatch)"""
import sys, pickle, hashlib
C = pickle.load(open(sys.argv[1], 'rb'))
h = hashlib.sha256()
h.update(repr((C['p'], list(C['names']), list(C['params']))).encode())
for poly in C['polys']:
    h.update(repr(sorted((tuple(e), c % C['p']) for e, c in poly.items() if c % C['p'])).encode())
d = h.hexdigest()
print('corehash %s %s (%d polys, names %s)' % (sys.argv[1], d, len(C['polys']), list(C['names'])))
if len(sys.argv) > 2 and not d.startswith(sys.argv[2]):
    print('MISMATCH: expected %s' % sys.argv[2]); sys.exit(1)
