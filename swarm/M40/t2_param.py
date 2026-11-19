"""M40 t2: reduced invariant system at a slice; msolve parametrisation mod p (format probe)."""
import sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m40_engine import Model
import m40_red
from qslib import msolve
p = 32003
M = Model(p, 9)
RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')
for hgs in [(1, 6, 1), (1, 6, 0)]:
    B = M.build(*hgs, verbose=False)
    Rd = m40_red.reduce_even(B)
    tag = 't2_%d_%d_%d' % hgs
    polys = list(Rd['inv'])
    info = msolve.write_input(os.path.join(RUNS, tag + '.ms'), polys, p, variables=Rd['ev'])
    print(info.variables, info.n_polys)
    t0 = time.time()
    run = msolve.run_msolve(info.path, timeout=300, mode='g2', threads=4)
    a = run.answer
    print(hgs, 'g2:', a.status, 'basis size', len(a.basis), 'vdim', a.vdim() if a.ok else None, '%.1fs rss %s' % (run.seconds, run.max_rss_kb))
    if hgs[2] != 0:
        run = msolve.run_msolve(info.path, info.path + '.sol', timeout=300, mode='solve', threads=4)
        print('solve:', run.answer.status, run.answer.degree, '%.1fs' % run.seconds)
        txt = open(info.path + '.sol').read()
        print(len(txt), txt[:300].replace('\n', ' '), '...', txt[-200:].replace('\n', ' '))
