"""M60: degree profile of a core pickle: per polynomial, stage, degree in each variable, unknown-degree, parameter
degree, total degree, terms; and which unknowns occur linearly (coefficient size)."""
import sys, pickle
D = pickle.load(open(sys.argv[1], 'rb'))
names, pars = D['names'], D['params']
pi = [names.index(q) for q in pars]; xi = [i for i in range(len(names)) if i not in pi]
st = D.get('stages', [None] * len(D['polys']))
print('vars', names, 'guards', D['guard_str'])
for k, f in enumerate(D['polys']):
    dv = [max(m[i] for m in f) for i in range(len(names))]
    dx = max(sum(m[i] for i in xi) for m in f); dp = max(sum(m[i] for i in pi) for m in f)
    td = max(sum(m) for m in f)
    lin = [names[i] for i in xi if dv[i] == 1]
    print('%2d st%s deg %s xdeg %d pdeg %d tdeg %d terms %d lin %s' % (k, st[k], dv, dx, dp, td, len(f), lin))
