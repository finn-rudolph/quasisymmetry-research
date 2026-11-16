"""M22 route 4: seeded sweep of second jets (a,h,k,r,t) with NON-ZERO strain s = (r+t)/2, invariant stage-L model
with the conditions W = 0 along the line (all visible x-derivatives of d_y G on the line). 'unit' = no such jet over
the algebraic closure of F_p.
Usage: swarm/sw run M22 swarm/M22/sweep3.py <stage> <prime> <seed> <count> [special]"""
import sys, json, random, time
from fractions import Fraction
from pathlib import Path
sys.path.insert(0, 'swarm/M22')
from wline_model import build, answer
from line_model import poly_str, write_ms, run_msolve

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
    slices += [(1, 1, 1, 1, 1), (0, 1, 1, 1, 1), (0, 1, 1, 2, 1), (1, 0, 1, 1, 1), (0, 0, 1, 1, 1), (2, 1, 1, 1, 2),
               (1, 1, 1, 1, 0), (1, 1, 1, 0, 1), (0, 2, 1, 2, 0), (0, 1, 1, 1, -3), (1, 1, -1, 1, 1),
               (Fraction(1, 5), 1, 1, 2, 3), (3, -2, 1, 1, 1), (0, 1, 1, 1, 2)]
for _ in range(count):
    while True:
        a, h, r, t = rnd(), rnd(), rnd(), rnd()
        if r + t != 0:
            break
    slices.append((a, h, 1, r, t))
out = []; bad = []
ts = time.time()
for i, sl in enumerate(slices):
    pars = [str(Fraction(v)) for v in sl]
    res = dict(pars=pars)
    try:
        M = build(L, pars, prime, 'all', False, verbose=False)
        names = list(M.names)
        eqs = [e for e in M.eqs if e]
        if any(e.is_constant() for e in eqs):
            res.update(unit=True, how='constant equation during elimination')
        else:
            active = sorted(set(j for e in eqs for j, d in enumerate(e.degrees()) if d > 0))
            vs = [names[j] for j in active][::-1] or ['dummy']
            src = f'swarm/M22/runs/sw3_{seed}_{i}.ms'
            write_ms(src, vs, prime, [poly_str(e, names) for e in eqs])
            rc, sec, txt = run_msolve(src, src + '.answer', 150)
            a = answer(txt)
            res.update(unit=(a in ('[1]:', '[1]')), rc=rc, seconds=round(sec, 2), equations=len(eqs), active=len(active),
                       leading=a[:200])
            Path(src).unlink(missing_ok=True); Path(src + '.answer').unlink(missing_ok=True)
    except Exception as e:
        res['error'] = repr(e)
    out.append(res)
    if not res.get('unit'):
        bad.append(pars)
    print(json.dumps(res)[:400], flush=True)
print('SUMMARY stage', L, 'prime', prime, 'slices', len(slices), 'NOT unit', len(bad), bad, 'seconds', round(time.time() - ts))
Path(f'swarm/M22/runs/sweep3_L{L}_p{prime}_seed{seed}.json').write_text(json.dumps(out, indent=1))
