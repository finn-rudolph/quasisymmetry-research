# Last updated 2026-11-28 02:04 by M115 (Claude Opus 5.5)
"""M115: rerun the experiment's verify.py (copy in swarm/M115/astra/, sha256 pinned) step by step, with timings.
usage: swarm/sw run M115 swarm/M115/review/run_verify.py [step ...]
steps: low repeated zero proj1 proj2 (default: all, in verify.main's order)."""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'astra'))
sys.dont_write_bytecode = True
import verify

steps = sys.argv[1:] or ['low', 'repeated', 'zero', 'proj1', 'proj2']
t00 = time.time()


def step(name, fn):
    t0 = time.time()
    fn()
    print('%-10s OK  %7.1f s' % (name, time.time() - t0), flush=True)


def proj(part):
    polys = verify.projection_inputs(part)
    print('  part %d: %d input polynomials, V-degrees %s' % (part, len(polys), [max(k[0] for k in p) for p in polys]),
          flush=True)
    verify.endpoint(part, polys)
    if part == 2:
        verify.endpoint(part, polys, at_zero=True)
    verify.modular_projection(part, polys)


table = {'low': verify.low_order, 'repeated': verify.repeated_root, 'zero': verify.zero_strain_branches,
         'proj1': lambda: proj(1), 'proj2': lambda: proj(2)}
for s in steps:
    step(s, table[s])
print('ALL REQUESTED STEPS PASSED in %.1f s' % (time.time() - t00))
