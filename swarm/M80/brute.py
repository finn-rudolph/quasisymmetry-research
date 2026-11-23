# Last updated 2026-11-23 11:35 by M80 (Claude Opus 5.5)
"""Independent check of floc.py's enumeration (F_p-rational part) by brute force: all (r, z) in F_p^2 at which, for
every order s, some undecided factor of S_(s,m) vanishes (numpy, each factor evaluated on the whole grid as
R C Z^T mod p).  usage: brute.py U1|U2|U3 p decided_file json_files...   (prints the points, sorted)"""
import sys, json, re
import numpy as np
TG = sys.argv[1]; P = int(sys.argv[2]); DFILE = sys.argv[3]; FILES = sys.argv[4:]
def parse(s):
    d = {}
    for sign, body in re.findall(r'([+-]?)\s*([^+-]+)', s.replace(' ', '')):
        co = -1 if sign == '-' else 1; er = ez = 0
        for fac in body.split('*'):
            if fac.startswith('r'): er += int(fac.split('^')[1]) if '^' in fac else 1
            elif fac.startswith('z'): ez += int(fac.split('^')[1]) if '^' in fac else 1
            else: co *= int(fac)
        d[(er, ez)] = d.get((er, ez), 0) + co
    return {k: v for k, v in d.items() if v}
def key(d): return min(tuple(sorted(d.items())), tuple(sorted((k, -v) for k, v in d.items())))
DEC = {key(parse(l.split('#')[0].strip())) for l in open(DFILE) if l.split('#')[0].strip()}
runs = [r for fn in FILES for r in json.load(open(fn))['runs'] if r['target'] == TG]
xs = np.arange(P, dtype=np.int64)
def powers(n):
    M = np.ones((P, n + 1), dtype=np.int64)
    for a in range(1, n + 1): M[:, a] = (M[:, a - 1] * xs) % P
    return M
PW = powers(200)
common = np.ones((P, P), dtype=bool)
for r in runs:
    vanish = np.zeros((P, P), dtype=bool)
    for s in r['factors']:
        d = parse(s)
        if key(d) in DEC: continue
        dr = max(a for a, b in d); dz = max(b for a, b in d)
        C = np.zeros((dr + 1, dz + 1), dtype=np.int64)
        for (a, b), c in d.items(): C[a, b] = c % P
        V = (PW[:, :dr + 1] @ C) % P
        V = (V @ PW[:, :dz + 1].T) % P
        vanish |= (V == 0)
    common &= vanish
pts = sorted(zip(*np.nonzero(common)))
print('%s mod %d: %d F_p-points of V(undecided products of all %d orders): %s' % (TG, P, len(pts), len(runs),
      ' '.join('(%d,%d)' % (int(a), int(b)) for a, b in pts)), flush=True)
