"""M60: weighted degrees of a core: for weights w on the unknowns (parameters weight 1), per polynomial the max
weighted degree, the spread (max - min) and the unknowns occurring in the weighted top form.
usage: wdeg60.py CORE.pkl "s1v=2,nr2=2,..." """
import sys, pickle
D = pickle.load(open(sys.argv[1], 'rb'))
names = D['names']
w = {n: 1 for n in names}
for it in sys.argv[2].split(','):
    v, x = it.split('='); w[v] = int(x)
wv = [w[n] for n in names]
out = []
for k, P in enumerate(D['polys']):
    wd = [sum(a * b for a, b in zip(m, wv)) for m in P]
    top = max(wd)
    tv = sorted({names[i] for m, d in zip(P, wd) if d == top for i, e in enumerate(m) if e and names[i] not in D['params']})
    out.append('%d:%d/%d%s' % (k, top, top - min(wd), '' if len(tv) == len([n for n in names if n not in D['params']]) else '[' + ','.join(tv) + ']'))
print(' '.join(out))
