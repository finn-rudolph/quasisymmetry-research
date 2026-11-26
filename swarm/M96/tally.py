"""M96 tally of the e2_cramer.py logs (runs/e2_full_*.txt, runs/scanH_*.txt): distinct slices, orbits, jets, failures,
the orbits on H and in E_T, and how often each F_i vanishes at the rational H orbits.  A slice that occurs on two
lines is counted once.
usage (repository root): swarm/sw run M96 swarm/M96/tally.py
Last updated 2026-11-26 09:33 by M96 (Claude Fable 5.2)
"""
import glob, re, collections

for pat, name in (('swarm/M96/runs/e2_full_*.txt', 'full slices (all orbits)'),
                  ('swarm/M96/runs/scanH_*.txt', 'line scans (orbits of degree <= 2)')):
    slices = {}
    Hrows = {}
    unusable = set()
    for f in sorted(glob.glob(pat)):
        cur = None
        for line in open(f).read().splitlines():
            m = re.match(r'slice \((\d+),(\d+),(\d+)\) p=(\d+): orbits \(degree.*?\): (.*?)\s+\(\d+s\)$', line)
            if m:
                key = (int(m.group(4)),) + tuple(int(x) for x in m.groups()[:3])
                slices[key] = m.group(5).split()
                continue
            m = re.match(r'slice \((\d+),(\d+),(\d+)\) p=(\d+): (no slice|no-answer|empty|positive)', line)
            if m:
                unusable.add((int(m.group(4)),) + tuple(int(x) for x in m.groups()[:3]))
            m = re.match(r'slice \((\d+),(\d+),(\d+)\) p=(\d+)$', line)
            if m:
                cur = (int(m.group(4)),) + tuple(int(x) for x in m.groups()[:3])
            m = re.search(r'H: mu = a\^T L = \((.*?)\), mu\.F = (\S+); sigma = \(row of S\)\.v = (\S+) = \(row of L\)\.F = '
                          r'(\S+); v in Pi: (\w+); F = \((.*?)\); g s = (\S+)', line)
            if m and cur:
                Hrows[(cur, m.group(1), m.group(6))] = m.groups()
    primes = collections.Counter(k[0] for k in slices)
    orbits = sum(len(v) for v in slices.values())
    jets = sum(int(re.match(r'\d+', o).group(0)) for v in slices.values() for o in v)
    fails = sum('FAIL' in o for v in slices.values() for o in v)
    nH = sum('H' in o for v in slices.values() for o in v)
    nE = sum('E' in o.replace('FAIL', '') for v in slices.values() for o in v)
    print('%s: %d distinct slices (%d unusable) at primes %s; %d orbits, %d jets; orbits where an identity fails: %d; '
          'orbits on H: %d, of these in E_T: %d' % (name, len(slices), len(unusable), dict(sorted(primes.items())),
                                                    orbits, jets, fails, nH, nE))
    if Hrows:
        zc = collections.Counter()
        bad = 0
        for (cur, _, _), (mu, muF, sig, LF, inPi, F, gs) in sorted(Hrows.items()):
            Fv = [x.strip() for x in F.split(',')]
            for i, x in enumerate(Fv):
                zc['F%d' % (i + 1)] += x == '0'
            zc['all of F1..F4'] += all(x == '0' for x in Fv[:4])
            bad += (muF != '0') or (sig != LF) or ((sig == '0') != (inPi == 'True'))
            print('   H: (%d,%d,%d) mod %d: mu = (%s), mu.F = %s, sigma = %s = (row of L).F = %s, v in Pi: %s, F = (%s)'
                  % (cur[1], cur[2], cur[3], cur[0], mu, muF, sig, LF, inPi, F))
        print('   rational H orbits: %d; predictions violated (mu.F != 0, sigma != (row of L).F, or sigma = 0 '
              'without v in Pi): %d; zeros among them: %s' % (len(Hrows), bad, dict(zc)))
