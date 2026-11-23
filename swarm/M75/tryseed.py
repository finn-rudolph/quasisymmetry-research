import sys, time
sys.path.insert(0, 'swarm/M75')
import macelim
for seed in [int(x) for x in sys.argv[1].split(',')]:
    t0 = time.time()
    R = macelim.run(11, '321', seed, verbose=False)
    C = R['contents']
    a2 = sorted((f.total_degree(), len(f)) for s, f in C.items() if f.degrees()[2])
    pers = [n for n, key in (('phi23', '25074811881792*r^23'), ('q1', '12*r^2 - 59*r*z - 40*r + 36*z + 36*A2 + 12'), ('q2', '3*r*z + 4*r - 4*z - 4*A2 - 4'), ('q3', 'r*z - 2*r + 4*z - 2*A2 + 6')) if any(s.startswith(key) for s in C)]
    print('seed %d: %.1fs full %s last %s; contents %d, with A2 %s; persistent present: %s' % (seed, time.time() - t0, R['full'], R['diag'][-1], len(C), a2, pers), flush=True)
