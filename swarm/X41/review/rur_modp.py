# Referee of X41 (Claude Opus 5.5), 2026-11-23. Evaluate X41's rational RUR (P, NX, NY, NH) modulo a prime p:
# list the F_p-rational parameter pairs (h, g) and backgrounds (a2, a3) it predicts.
# usage: rur_modp.py p [p ...]   (prints, per prime, the roots t of P mod p and the F_p points with g^2 = t)
import gzip, json, glob, sys
from fractions import Fraction
from flint import nmod_poly
R = 'swarm/X41/runs/'
P = [int(c) for c in json.loads(gzip.open(R + 'rur_candidate_P.json.gz').read())['primitive_integer_coefficients']]
def load(name):
    d = json.loads(gzip.open(R + f'rur_smooth_{name}_k1024.json.gz').read())
    if 'serialized_json_parts' in d:
        parts = sorted(glob.glob(R + f'rur_smooth_{name}_k1024_part*.txt.gz'))
        d = json.loads(''.join(gzip.open(p, 'rt').read() for p in parts))
    return [Fraction(c['value']) for c in d['coefficient_candidates']]
N = {k: load(k) for k in ('NX', 'NY', 'NH')}
def modq(x, p):
    if x.denominator % p == 0: return None
    return x.numerator * pow(x.denominator, -1, p) % p
def points(p):
    Lc = P[-1] % p
    if Lc == 0: return 'bad (leading coefficient)', []
    Pp = nmod_poly([c % p for c in P], p)
    if Pp.gcd(Pp.derivative()).degree() > 0: bad = 'P not squarefree mod p'
    else: bad = ''
    Nm = {}
    for k, v in N.items():
        cs = [modq(c, p) for c in v]
        if any(c is None for c in cs): return 'bad (denominator of %s)' % k, []
        Nm[k] = nmod_poly(cs, p)
    dP = Pp.derivative()
    out = []
    for r, m in Pp.roots():
        t = int(r)
        dp = int(dP(r)) * pow(Lc, -1, p) % p          # p'(t) with p = P/L
        if dp == 0: out.append((t, m, 'p\'(t)=0')); continue
        X, Y, H = (int(Nm[k](r)) * pow(dp, -1, p) % p for k in ('NX', 'NY', 'NH'))
        sq = [g for g in range(1, p) if g * g % p == t] if p < 200000 else []
        for g in sq:
            out.append((t, m, dict(h=H * g % p, g=g, a2=X * g % p, a3=Y * g % p)))
        if not sq: out.append((t, m, 'no square root in F_p'))
    return bad, out
if __name__ == '__main__':
    for p in map(int, sys.argv[1:]):
        bad, out = points(p)
        print('p', p, bad, 'roots', len(set(o[0] for o in out)), flush=True)
        for o in out: print('  ', o)
