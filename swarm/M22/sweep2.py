"""M22: seeded random sweep of zero-strain second jets at stage L with the line conditions (msolve, mod p).
Usage: swarm/sw run M22 swarm/M22/sweep2.py <stage> <prime> <seed> <count> [special]
'special' adds a fixed list of degenerate slices (a = 0, h = 0, r = 0, k < 0, ...)."""
import sys, json, random, time
from fractions import Fraction
from pathlib import Path
sys.path.insert(0, 'swarm/M22')
from sweep_line import run_slice

L = int(sys.argv[1]); prime = int(sys.argv[2]); seed = int(sys.argv[3]); count = int(sys.argv[4])
special = len(sys.argv) > 5
rng = random.Random(seed)


def rnd(allow_zero=True):
    while True:
        v = Fraction(rng.randint(-6, 6), rng.randint(1, 4))
        if allow_zero or v != 0:
            return v


slices = []
if special:
    slices += [(0, 1, 1, 1), (0, 0, 1, 1), (0, 2, 1, 2), (0, 1, 1, 0), (1, 0, 1, 0), (1, 1, 1, 0), (2, 0, 1, -1),
               (1, 1, -1, 1), (-2, 3, 1, 1), (1, 1, 1, -1), (0, 1, 1, -3), (Fraction(1, 7), 1, 1, 2),
               (1, Fraction(-1, 2), 1, Fraction(1, 2)), (3, 3, 1, 3), (1, 2, 1, 1), (0, 0, 1, 0)]
for _ in range(count):
    slices.append((rnd(), rnd(), 1, rnd()))
out = []; bad = []
ts = time.time()
for i, (a, h, k, r) in enumerate(slices):
    pars = [str(Fraction(a)), str(Fraction(h)), str(Fraction(k)), str(Fraction(r)), str(-Fraction(r))]
    try:
        res = run_slice(L, prime, f'sw2_{seed}_{i}', pars, seconds=120)
    except Exception as e:
        res = dict(pars=pars, error=repr(e))
    out.append(res)
    t = res.get('tests', {})
    ay = t.get('ux_110', {}); az = t.get('ux_101', {})
    okay = all((x.get('unit') or 'skipped' in x) for x in (ay, az)) and 'error' not in res
    # a skipped test means alpha is identically 0 or a non-zero constant: record which
    if not okay:
        bad.append(pars)
    print(json.dumps(dict(pars=pars, ok=okay, base=t.get('base', {}).get('leading', '')[:120],
                          ay=ay.get('unit', ay.get('skipped')), az=az.get('unit', az.get('skipped')),
                          W=res.get('W'), err=res.get('error'))), flush=True)
print('SUMMARY stage', L, 'prime', prime, 'slices', len(slices), 'not ok', len(bad), bad, 'seconds', round(time.time() - ts))
Path(f'swarm/M22/runs/sweep2_L{L}_p{prime}_seed{seed}.json').write_text(json.dumps(out, indent=1))
