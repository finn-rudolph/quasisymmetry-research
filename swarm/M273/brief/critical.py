"""Longest chain of recorded module times through the import graph (unrecorded modules count 0 s).
A lower bound on the elapsed time of a cold build with unlimited cores. Usage: critical.py (after coverage.py)."""
import json, os, functools, sys
here = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(here, '..', '..', '..', 'scratch', 'M273', sys.argv[1] if len(sys.argv) > 1 else 'coverage_plus.json')))
deps, best = d['deps'], d['best']
sys.setrecursionlimit(100000)
@functools.lru_cache(None)
def fin(m):
    pre = max((fin(x) for x in deps[m]), default=(0.0, ()))
    return (pre[0] + best.get(m, 0.0), pre[1] + ((m,) if best.get(m, 0) > 0 else ()))
end = max(deps, key=lambda m: fin(m)[0])
t, chain = fin(end)
print('longest recorded chain %.0f s (%.1f h), ending at %s' % (t, t / 3600, end))
for m in chain:
    print('  %8.0f s  %s' % (best[m], m))
print('sum of all recorded times %.0f s; share of the chain %.0f%%' % (sum(best.values()), 100 * t / sum(best.values())))
