import json, sys
E = json.load(open(sys.argv[1]))
names = E['names']
act = E['active']
idx = {n: names.index(n) for n in act}
unk = [n for n in act if n not in ('h', 's')]
print('active', act, 'neq', len(E['equations']))
def info(d):
    degs = {n: 0 for n in act}; tdu = 0; mx = 0
    for e, c in d.items():
        e = list(map(int, e.split(',')))
        for n in act:
            degs[n] = max(degs[n], e[idx[n]])
        tdu = max(tdu, sum(e[idx[n]] for n in unk))
        mx = max(mx, len(str(c)))
    return degs, tdu, len(d), mx
for i, eq in enumerate(E['equations']):
    degs, tdu, nt, mx = info(eq)
    print('E%d' % i, 'terms', nt, 'deg_unk', tdu, ' '.join('%s:%d' % (n, degs[n]) for n in act), 'maxcoeflen', mx)
degs, tdu, nt, mx = info(E['gM'])
print('gM', 'terms', nt, 'deg_unk', tdu, ' '.join('%s:%d' % (n, degs[n]) for n in act))
print('guards', E['guards'])
