import sys
sys.path.insert(0, 'swarm/M75')
import macelim
base = None
for perm, seed in [('321', 0), ('321', 1), ('321', 2), ('321', 3), ('321', 4), ('321', 5)]:
    R = macelim.run(11, perm, seed, verbose=False)
    C = R['contents']
    a2 = {s: f for s, f in C.items() if f.degrees()[2]}
    desc = sorted((f.total_degree(), len(f)) for f in a2.values())
    if base is None: base = set(C)
    print('perm %s seed %d: full %s, last diag %s; contents %d (with A2: %d: %s); common with first: %d, of them with A2: %d; A2-free: %s' % (
        perm, seed, R['full'], R['diag'][-1], len(C), len(a2), desc, len(base & set(C)), len(set(a2) & base),
        sorted(s for s in C if s not in a2)[:40]), flush=True)
