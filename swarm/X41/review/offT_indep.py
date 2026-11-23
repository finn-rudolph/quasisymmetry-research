# Referee of X41 (Claude Opus 5.5, forked reader), 2026-11-23: independent check of X41 offT_finiteness: Sylvester pencils at r=5 (spot evaluations vs stored),
# gcds of stored r=5 and z=1 pencils, and the global z-degree bound 379 of R1 via the weighted leading matrix.
import json, gzip, re, random, sys, time
from fractions import Fraction
from flint import fmpq_mat, fmpz_poly, fmpq_poly, fmpq
def Q(x): return fmpq(x.numerator, x.denominator)
sys.set_int_max_str_digits(0)
R = '/home/d92/Code/mhd/swarm/X41/runs/'
t0 = time.time()
def parse(s):
    s = s.replace(' ', '')
    toks = re.findall(r'[+-]?[^+-]+', s)
    out = {}
    for t in toks:
        sign = -1 if t[0] == '-' else 1
        t = t.lstrip('+-')
        c = Fraction(1); e = {'A': 0, 'r': 0, 'z': 0}
        for f in t.split('*'):
            if f[0].isdigit():
                c *= Fraction(f)
            else:
                v, _, k = f.partition('^'); e[v] += int(k) if k else 1
        key = (e['A'], e['r'], e['z']); out[key] = out.get(key, 0) + sign * c
    return out
co = json.loads(gzip.decompress(open(R + 'check_offT_cofactors.json.gz', 'rb').read()))
cof = {m: [parse(x) for x in v] for m, v in co['cofactors'].items()}
print('parsed %.1fs' % (time.time() - t0), flush=True)
def coeffsA(p):
    m = max(k[0] for k in p); out = [dict() for _ in range(m + 1)]
    for (a, r, z), c in p.items(): out[a][(r, z)] = out[a].get((r, z), 0) + c
    return out
def sylv(p, q):
    cp, cq = coeffsA(p), coeffsA(q); m, n = len(cp) - 1, len(cq) - 1
    M = []
    for i in range(n): M.append([{}] * i + cp + [{}] * (n - i - 1))
    for i in range(m): M.append([{}] * i + cq + [{}] * (m - i - 1))
    return M
def ev(entry, r, z): return sum((c * Fraction(r) ** a * Fraction(z) ** b for (a, b), c in entry.items()), Fraction(0))
def detat(M, r, z):
    n = len(M); return fmpq_mat(n, n, [Q(ev(e, r, z)) for row in M for e in row]).det()
specs = [('bfree', 'r5'), ('bfree', 'z1'), ('bfreelocal', 'r5'), ('bfreelocal', 'z1'), ('bfreeprofile', 'r5'), ('bfreeprofile', 'z1')]
pencils = {'r5': [], 'z1': []}
rnd = random.Random(7)
for model, fix in specs:
    d = json.loads(gzip.decompress(open(R + 'scaled_offset_resultant_%s_%s.json.gz' % (model, fix), 'rb').read()))
    for rec in d['pencils']:
        i, j = rec['pair']; M = sylv(cof[model][i], cof[model][j]); n = len(M); assert n == rec['size'], (n, rec['size'])
        stored = fmpz_poly([int(c) for c in rec['coefficients_ascending']])
        scale = 1
        for x in rec['row_integer_denominators']: scale *= int(x)
        ok = True
        for trial in range(2):
            x = rnd.randint(-10**6, 10**6)
            r, z = (5, x) if fix == 'r5' else (x, 1)
            ok &= (detat(M, r, z) * scale == fmpq(int(stored(x))))
        print(model, fix, 'pair', rec['pair'], 'size', n, 'stored degree', stored.degree(), 'two random exact evaluations match', ok, '%.1fs' % (time.time() - t0), flush=True)
        pencils[fix].append(stored)
        if model == 'bfree' and fix == 'r5' and rec['pair'] == [0, 1]:
            # global degree bound check via dual weights
            u, v = rec['row_dual'], rec['column_dual']; assert sum(u) + sum(v) == 380
            for a in range(n):
                for b in range(n):
                    assert all(zz <= u[a] + v[b] for (rr, zz) in M[a][b]), 'dual inequality fails'
            N0 = [[{rr: c for (rr, zz), c in M[a][b].items() if zz == u[a] + v[b]} for b in range(n)] for a in range(n)]
            rowdeg = sum(max([max(e) for e in row if e] or [0]) for row in N0)
            vals = [fmpq_mat(n, n, [Q(sum((c * Fraction(rr0) ** k for k, c in e.items()), Fraction(0))) for row in N0 for e in row]).det() for rr0 in range(rowdeg + 1)]
            print('  R1 weighted leading matrix: row-degree sum', rowdeg, 'det zero at all', rowdeg + 1, 'points:', all(x == 0 for x in vals), flush=True)
for fix in ('r5', 'z1'):
    g = pencils[fix][0]
    for p in pencils[fix][1:]: g = g.gcd(p)
    print(fix, 'degrees', [p.degree() for p in pencils[fix]], 'gcd', g, flush=True)
print('total %.1fs' % (time.time() - t0))
