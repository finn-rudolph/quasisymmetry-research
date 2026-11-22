"""Referee of M65: rerun the lane's own Krawczyk certificate (m65_core.System.krawczyk, unchanged code from git) at
the STORED points of runs/*.json (no re-polishing), on a scratch copy of the repository.  Prints margins and time.
usage: ref_recert_core10.py JSON [JSON ...]"""
import sys, os, json, time
from fractions import Fraction
sys.path.insert(0, os.path.join(os.environ['M65DIR']))
import m65_core as MC
t0 = time.time()
core = MC.Core()
print('core loaded %.1fs; FastPoly selftest: %s' % (time.time() - t0, core.selftest()), flush=True)
for path in sys.argv[1:]:
    for k, z in enumerate(json.load(open(path))):
        t1 = time.time()
        S = MC.System(core, tuple(z['rows']), tuple(z['free']), {a: Fraction(b) for a, b in z['fixed'].items()})
        w = [MC.F2q(Fraction(x)) for x in z['w']]
        bits = max(max(int(abs(x.p)).bit_length(), int(x.q).bit_length()) for x in w)
        ok, info = S.krawczyk(w, rho_bits=600)
        print('%s[%d] rows %s free %s fixed %s: stored point %d bits; Krawczyk %s, max margin %.2e; %.1fs'
              % (os.path.basename(path), k, z['rows'], z['free'], z['fixed'], bits, 'PASS' if ok else 'FAIL',
                 max(info['margins']), time.time() - t1), flush=True)
print('total %.1fs' % (time.time() - t0))
