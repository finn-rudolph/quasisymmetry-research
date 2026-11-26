"""Referee's own check (X42 short referee): a Kummer variant equals the input with x -> x^w substituted.
# Last updated 2026-11-26 18:34 by the short referee of X42 (Claude Opus 5.5)
usage: kummer_check.py ORIG.ms VARIANT.ms name=w[,name=w...]  (variables not named keep weight 1)
Parses both msolve files independently of qslib/cal104 (strict form: vars line, char line, comma-separated
polynomials of terms c*x^e*...), applies the exponent scaling to ORIG and compares the polynomial multisets."""
import sys, re
def parse(fn):
    txt = open(fn).read()
    lines = txt.split('\n', 2)
    vs = [v.strip() for v in lines[0].split(',')]
    p = int(lines[1].strip())
    body = lines[2].replace('\n', '').replace(' ', '')
    polys = []
    for ptxt in body.split(','):
        if not ptxt: continue
        d = {}
        for term in re.findall(r'[+-]?[^+-]+', ptxt):
            sign = -1 if term[0] == '-' else 1
            term = term.lstrip('+-')
            c = 1; e = [0]*len(vs)
            for f in term.split('*'):
                if re.fullmatch(r'\d+', f): c *= int(f); continue
                if '^' in f: v, k = f.split('^'); k = int(k)
                else: v, k = f, 1
                e[vs.index(v)] += k
            key = tuple(e); d[key] = (d.get(key, 0) + sign*c) % p
        polys.append(frozenset((k, c) for k, c in d.items() if c))
    return vs, p, polys
vs0, p0, P0 = parse(sys.argv[1]); vs1, p1, P1 = parse(sys.argv[2])
w = {kv.split('=')[0]: int(kv.split('=')[1]) for kv in sys.argv[3].split(',')}
assert vs0 == vs1 and p0 == p1, (vs0, vs1, p0, p1)
W = [w.get(v, 1) for v in vs0]
S0 = sorted(sorted((tuple(a*b for a, b in zip(k, W)), c) for k, c in poly) for poly in P0)
S1 = sorted(sorted(poly) for poly in P1)
print('vars', vs0, 'p', p0, 'weights', W)
print('polys', len(P0), len(P1), 'terms', sum(map(len, P0)), sum(map(len, P1)))
print('EQUAL' if S0 == S1 else 'DIFFERENT')
sys.exit(0 if S0 == S1 else 1)
