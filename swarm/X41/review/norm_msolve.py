# Referee of X41 (Claude Opus 5.5), 2026-11-23: msolve degree of X41's ten norm equations P_0..P_9 in (r, z) mod p,
# and with the boundary r (r+6)(r-2) z inverted (Rabinowitsch). X41: 828 = 806 + 22 at 65521, 65519.
import gzip, json, sys, re
from fractions import Fraction
sys.path.insert(0, '.')
from qslib import msolve
p, scratch = int(sys.argv[1]), sys.argv[2]
TERM = re.compile(r'([+-]?)\s*([^+-]+)')
def parse(s, names):
    out = {}
    for sign, body in TERM.findall(s.replace(' ', '')):
        co = Fraction(-1 if sign == '-' else 1); mon = [0] * len(names)
        for fac in body.split('*'):
            if '^' in fac: nm, pw = fac.split('^'); pw = int(pw)
            else: nm, pw = fac, 1
            if nm in names: mon[names.index(nm)] += pw
            else: co *= Fraction(nm)
        out[tuple(mon)] = out.get(tuple(mon), 0) + co
    return {k: v for k, v in out.items() if v}
for guard in (False, True):
    names = ['r', 'z'] + (['w'] if guard else [])
    polys = [parse(json.loads(gzip.open('swarm/X41/runs/constructed_norm_integer_l%d.part000' % j).read())['primitive_quotient'], names) for j in range(10)]
    if guard:   # w * r (r+6)(r-2) z - 1 = w (r^3 + 4 r^2 - 12 r) z - 1
        polys.append({(3, 1, 1): Fraction(1), (2, 1, 1): Fraction(4), (1, 1, 1): Fraction(-12), (0, 0, 0): Fraction(-1)})
    path = '%s/norm_p%d_%s.ms' % (scratch, p, 'sat' if guard else 'all')
    msolve.write_input(path, polys, p, names)
    run = msolve.run_msolve(path, timeout=1800, mode='g2', threads=1)
    a = run.answer
    print('p=%d %s: %.1fs maxrss %s kB: ok %s unit %s basis %d vdim %s' % (p, 'boundary inverted' if guard else 'all ten', run.seconds,
          run.max_rss_kb, a.ok, a.ok and a.is_unit, len(a.basis) if a.ok else -1, a.vdim() if a.ok else None), flush=True)
