# Last updated 2026-11-27 09:30 by the referee of X47 (Claude Opus 5.5)
"""Referee second engine for X47's modular T1 tests: Singular std from the msolve input itself (no msolve basis),
then the normal form of the target monomial. usage: ref_t1sing.py INPUT.ms TARGET [--seconds S] [--gb G]"""
import argparse, hashlib
from pathlib import Path
from qslib import singular

ap = argparse.ArgumentParser(); ap.add_argument('ms'); ap.add_argument('target')
ap.add_argument('--seconds', type=float, default=600); ap.add_argument('--gb', type=float, default=2.8)
a = ap.parse_args()
print('input sha256', hashlib.sha256(Path(a.ms).read_bytes()).hexdigest(), 'target', a.target, flush=True)
head = "\n".join(singular.from_msolve_input(a.ms))
sc = [head, 'option(redSB);', 'ideal G = std(I);', singular.emit('T1', 'reduce(%s,G)==0' % a.target),
      singular.emit('size', 'size(G)'), singular.emit('dim', 'dim(G)')]
ans = singular.run('\n'.join(sc), timeout=a.seconds, max_rss_gb=a.gb, cores='4-7')
print(ans.summary(), ans.values if ans.ok else ans.reason, flush=True)
if not ans.ok or ans.values.get('T1') != '1':
    raise SystemExit(3)
