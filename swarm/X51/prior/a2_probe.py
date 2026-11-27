# Last updated 2026-11-27 14:45 by the prior-art checker of X51
"""Stratum A2 (kappa_6 in m, an e5_1 pole with res(g e5_1) = 0, h s units, core bounded): a weaker necessary residue
system, at one (h, s) mod 65521. X45's bounded two-link residue system (wall.build: 28 stage-9 rows and F1..F4 at
g = 0) at e5_1 = 0, with kappa_6 = P5 = 0, and the two rows that carry u P5 slopes ((9,(0,4,1)) and F4) DROPPED (the
exact residue system keeps one combination of them; dropping both is still necessary). Guards: h s, and optionally W2.
A [1] with the W2 guard excludes A2 with W2 a unit at that (h, s); without it, the dimension says what survives.
Usage: a2_probe.py h s"""
import sys
from pathlib import Path
root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root / 'X45')); sys.path.insert(0, str(root / 'M40'))
from flint import nmod_mpoly_ctx, Ordering
from qslib import msolve
from audit import load, parts, P
from wall import build
from wzero import coefficients
from m40_red import reduce_ff, _coeffs_in, _strip_units
hv, sv = (int(a) % P for a in sys.argv[1:3])
names, ctx, rows, om = load()
v, F, k, p3, p5, dk, dl, cf = parts(names, ctx, rows, om)
dst, eq9, eq10, kap, fp5, U = build()
labels = [lab for lab, f in rows.items() if lab[0] < 10]
assert len(labels) == len(eq9)
drop = labels.index((9, (0, 4, 1)))
ns = list(dst.names()); gen = dict(zip(ns, dst.gens()))
w2 = cf(coefficients()[2])
zz = dst.from_dict({tuple(e[names.index(n)] if n in names else 0 for n in ns): int(c.p) * pow(int(c.q), -1, P) % P
                    for e, c in w2.to_dict().items()})
# fix (h, s) and e5_1 = 0
img = [dst.constant(hv) if n == 'ph' else dst.constant(sv) if n == 'ps' else dst.constant(0) if n == 'e5_1' else gen[n] for n in ns]
sub = lambda f: f.compose(*img)
base = [sub(f) for i, f in enumerate(eq9) if i != drop] + [sub(f) for f in eq10[:3]] + [sub(kap), sub(fp5)]
zz = sub(zz)
R = reduce_ff(base, dst, units=(), param_pivots=False, verbose=False)
assert not R['guards']
for n, num, pv in R['elim']:
    j = ns.index(n); d = zz.degrees()[j]
    if d:
        zz = sum(c * num ** t * pv ** (d - t) for t, c in _coeffs_in(zz, j, dst).items())
print(f'(h,s)=({hv},{sv}): {len(base)} rows -> {len(R["polys"])} after unit elimination in {R["used"]}', flush=True)
scratch = root / 'X51' / 'scratch'; scratch.mkdir(exist_ok=True)
for tagged in (True, False):
    used = [n for i, n in enumerate(ns) if any(f.degrees()[i] > 0 for f in R['polys'] + ([zz] if tagged else []))]
    path = scratch / f'a2_{hv}_{sv}_{"W" if tagged else "A"}.ms'
    out = msolve.write_input(path, R['polys'], P, used, guards=[zz] if tagged else [])
    r = msolve.run_msolve(path, timeout=600, mode='g2', threads=2, cores='0-3', max_rss_gb=2.5)
    a = r.answer
    print(f'  {"W2 guarded" if tagged else "unguarded "}: input {out.sha256[:16]}, {len(used)} variables: '
          f'{"UNIT" if a.is_unit else "BASIS"}' + ('' if a.is_unit else f', {len(a.basis)} elements, leading monomials '
          f'{sorted(set(str(x) for x in a.leading_monomials()))[:12]}; basis {[str(x)[:60] for x in a.basis][:4]}'), flush=True)
