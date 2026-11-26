import pickle, os, sys
ROOT = os.getcwd()
Q = pickle.load(open(os.path.join(ROOT, 'swarm/M56/runs/qmodel.pkl'), 'rb'))
print('names', Q['names'])
print('keys', list(Q.keys()))
print('inv_labels', Q['inv_labels'])
print('onames', Q['onames'])
print('odd_labels', Q['odd_labels'])
print('ex keys', list(Q['ex'].keys())[:60], len(Q['ex']))
E = pickle.load(open(os.path.join(ROOT, 'swarm/M79/scratch/tmp/evencore_q.pkl'), 'rb'))
print('E keys', list(E.keys()))
names = E['names']
def show(d, maxterms=12):
    out = []
    for m, c in list(d.items())[:maxterms]:
        out.append('%s*%s' % (c, '*'.join('%s^%d' % (names[i], e) for i, e in enumerate(m) if e)))
    return ' + '.join(out) + (' ... (%d terms)' % len(d) if len(d) > maxterms else '')
for v, num, cf in E['elim']:
    print(v, '| num terms', len(num), '| cf:', show(cf))
for k in E.keys():
    if k not in ('elim', 'names'):
        val = E[k]
        try:
            print(k, type(val), len(val))
        except Exception:
            print(k, val)
