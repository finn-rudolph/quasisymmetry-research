"""M123 referee, CONES addendum (1 Dec): degrees of the cone families in their parameters, a structural proxy for the
msolve cost (the eps = 1 slices exceed the workstation's 3 GB, review/logs/cones_m60_chart.txt).

For each family (h, g, s, eps) = (polynomials in a, c), with the referee's exporter (review/export_ms.py): the number of
terms of each of the ten generators, their largest degree in a, in c, and in a + c, summed over the ten.

usage: swarm/sw run M123 swarm/M123/review/cones_degrees.py RESIDUALS
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from export_ms import build, m_parse                                 # noqa: E402
from refcheck import read_residuals, grading                         # noqa: E402

FAMILIES = [   # tag, h, g, s, eps; cluster result
    ('cone_hs', '1', 'a', '1', 'c', 'UNIT, 32 GB'),
    ('cone_3g7h', '3', '(-7)', 'a', 'c', 'UNIT, 19 GB'),
    ('cone_2g7s', 'a', '(-7)', '2', 'c', 'UNIT, 206 GB'),
    ('cone_v0', '1', '4-4*a', 'a', 'c', 'UNIT, 188 GB'),
    ('cone_M60', '3+5*a', '(-7)+2*a', '2+11*a', 'c', 'killed at 380 GiB'),
    ('cone_M60h41', '41', '41*a', '81+23*a', 'c', 'not run'),
]
sha, res = read_residuals(sys.argv[1])
rhos, _ = grading(res)
print(f'residuals sha256 {sha}')
for tag, h, g, s, e, known in FAMILIES:
    fam = [m_parse(t, ['a', 'c']) for t in (h, g, s, e)]
    gens = build(res, rhos, ['a', 'c'], fam)
    terms = [len(G) for G in gens]
    da = [max(m[5] for m in G) for G in gens]
    dc = [max(m[6] for m in G) for G in gens]
    dac = [max(m[5] + m[6] for m in G) for G in gens]
    print(f'{tag:12s} ({h}, {g}, {s}, {e}) [{known}]: terms {sum(terms)} {terms}; deg_a {da} (sum {sum(da)}); '
          f'deg_c {dc}; deg_(a+c) sum {sum(dac)}', flush=True)
