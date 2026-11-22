"""M68: read frob.py outputs and decide what the Frobenius cycle types say about the monodromy group G of the
stage-9 cover, at each prime separately (group-theoretic reading in frob_analyse_lib.py):
- usable point: vdim = deg = n (generic degree) and squarefree eliminant (reduced fibre, separating form);
- transitivity: an orbit of size a (0 < a < n) of G must be a sum of cycle lengths of EVERY element; intersect the
  sets of subset sums over the usable points; empty intersection => G transitive;
- primitivity + Jordan: a cycle of prime length q with n/2 < q <= n-3 gives a q-cycle in G (power by the other
  lengths, coprime to q); transitive + q-cycle with q > n/2 => primitive; primitive + q-cycle with q <= n - 3
  => G contains A_n (Jordan);
- parity: sign = (-1)^(n - #cycles); both signs at ONE prime => the discriminant is not a constant times a square,
  so the geometric group is not inside A_n either.
usage: python swarm/M68/prior/frob_analyse.py n FILE.jsonl ...
Last updated 2026-11-22 11:05 by the M68 prior-art checker (Claude Opus 5.5)"""
import sys, os, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from frob_analyse_lib import analyse

n = int(sys.argv[1])
for fn in sys.argv[2:]:
    R = [json.loads(l) for l in open(fn) if l.startswith('{')]
    use = [r for r in R if r.get('vdim') == n and r.get('deg') == n and r.get('sqfree')]
    other = collections.Counter()
    for r in R:
        if not (r.get('vdim') == n and r.get('deg') == n and r.get('sqfree')):
            other[(r.get('vdim'), r.get('deg'), r.get('sqfree'))] += 1
    print('== %s: %d points, %d usable (vdim = deg = %d, squarefree); others (vdim, eliminant degree, squarefree): '
          '%s' % (os.path.basename(fn), len(R), len(use), n, dict(other)))
    if use:
        analyse(use, n)
