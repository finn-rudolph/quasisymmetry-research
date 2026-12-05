"""Third referee of M132: an independent check that every census survivor is a reduction of P*, and of the census
table, read directly from the committed cluster logs (not from census_match.py's hard-coded list, not from the lane's
orbit_ideal.coords_mod).

P* comes from the FIRST REFEREE's characteristic-0 basis (review/runs/hel_indep_0_basis.txt; their own derivation of
the helical-axis level-<=4 system, Singular-certified, verdict 2), not from the lane's exact_point.json. On the helical
family at x = 0 (Theorem A): k = 1, gam = y, bet = (y - w)/2, rho = q1(0) = w^2 + h_F/2 - y^2/2, 14 w = 51 y. For each p:
solve the basis mod p (leading coefficients must be units), and predict the census points: a conjugate with
gam^2 = G a nonzero square gives the two k = 1 points (g, b) = +-(sqrt G, Z/sqrt G); G a non-square gives the two
twisted-chart points g = +-sqrt(G/nu), b = Z/(nu g); gam bet = 0 is outside the census domain. Then compare with the
survivors of every complete run, exactly, and recompute the table's counts and random-model numbers. Exact mod p.

Addendum 4 (5 Dec, M132 referee of C53t/C61t): the same script with the twisted reruns at p = 53 and 61 added
(R15/cluster_out/M132_C53t, R15 and R16/cluster_out/M132_C61t); logs with no merge block (jobs stopped by the time
limit before merging) are listed and skipped, as incomplete merges are."""
import ast, re, sys
from pathlib import Path
import sympy as sp
ROOT = Path(__file__).resolve().parents[4]
basis_txt = (ROOT / 'swarm/M132/review/runs/hel_indep_0_basis.txt').read_text()
body = basis_txt[basis_txt.index('['):basis_txt.rindex(']') + 1]
names = 'zg0 w y hF hFF hFFF omF omG lFF lFG lGG ii'.split()
S = {n: sp.Symbol(n) for n in names}
B = [sp.sympify(s.strip(), locals=S) for s in body.strip('[]:\n ').split(',')]
v = S
# pick the basis elements we need (by their variables), as polynomials over Z
def find(pred):
    m = [b for b in B if pred(b.free_symbols)]
    assert len(m) == 1, m
    return sp.Poly(m[0], *sorted(m[0].free_symbols, key=str))
q_lgg = find(lambda fs: fs == {v['lGG']} and sp.degree(sp.Add(*[b for b in B if b.free_symbols == {v['lGG']}]), v['lGG']) == 2)
lin = {k: find(lambda fs, k=k: fs == {v[k], v['lGG']}) for k in ('hF', 'hFF', 'omF', 'lFF')}
yq = find(lambda fs: fs == {v['y'], v['lGG']})
wy = find(lambda fs: fs == {v['w'], v['y']})
assert sp.expand(wy.as_expr() - (14 * v['w'] - 51 * v['y'])) == 0
print('basis elements used:', q_lgg.as_expr(), '|', yq.as_expr(), '|', wy.as_expr(), '|',
      '; '.join(str(lin[k].as_expr()) for k in lin))
LC = [q_lgg.LC(), yq.coeff_monomial(v['y'] ** 2)] + [lin[k].coeff_monomial(v[k]) for k in lin] + [14, 28]


def sqrt_mod(a, p):
    a %= p
    r = [x for x in range(p) if x * x % p == a]
    return r


def predict(p):
    nu = next(a for a in range(2, p) if pow(a, (p - 1) // 2, p) == p - 1)
    bad = [c for c in LC if c % p == 0]
    if bad:
        return None, 'bad reduction (leading coefficients %s)' % bad
    out = {'k=1': set(), 'twisted': set()}
    notes = []
    roots = [r for r in range(p) if q_lgg.as_expr().subs(v['lGG'], r) % p == 0]
    for L in roots:
        G = (-(68600 * L - 435512) * pow(20595391, -1, p)) % p            # y^2
        c = []
        for k in ('hF', 'hFF', 'omF', 'lFF'):
            P_ = lin[k]
            a1 = P_.coeff_monomial(v[k]); a0 = P_.as_expr().subs({v[k]: 0, v['lGG']: L})
            c.append((-a0 * pow(int(a1), -1, p)) % p)
        c.append(L)
        hF = c[0]
        Z = (-37 * G * pow(28, -1, p)) % p                                    # gam bet = y (y - w)/2, w = 51 y/14
        rho = ((51 * 51 * pow(196, -1, p) - pow(2, -1, p)) * G + hF * pow(2, -1, p)) % p
        if G == 0 or Z == 0:
            notes.append('conjugate lGG = %d: gam^2 = %d, gam bet = %d mod p: outside the census domain' % (L, G, Z))
            continue
        if pow(G, (p - 1) // 2, p) == 1:
            for g in sqrt_mod(G, p):
                out['k=1'].add((g, Z * pow(g, -1, p) % p, rho, tuple(c)))
        else:
            for g in sqrt_mod(G * pow(nu, -1, p), p):
                out['twisted'].add((g, Z * pow(nu * g, -1, p) % p, rho, tuple(c)))
    return out, '; '.join(notes) or 'D %s mod p' % ('a residue' if roots else 'a non-residue (no F_p-rational conjugate)')


# the complete runs and their committed logs
RUNS = [(13, 'k=1', 'swarm/M132/review/census/merge_p13.txt', 0), (13, 'twisted', 'swarm/M132/review/census/merge_p13.txt', 1),
        (17, 'k=1', 'swarm/M132/brief/census_p17_K12_H30.txt', 0), (17, 'twisted', 'swarm/M132/lane/census_out/census_p17_twisted.txt', 0)]
for p, ch, d in [(29, 'k=1', 'R14/cluster_out/M132_C29'), (29, 'twisted', 'R14/cluster_out/M132_C29t'),
                 (37, 'k=1', 'R14/cluster_out/M132_C37'), (37, 'twisted', 'R14/cluster_out/M132_C37t'),
                 (41, 'k=1', 'R14/cluster_out/M132_C41'), (41, 'twisted', 'R15/cluster_out/M132_C41t'),
                 (53, 'k=1', 'R14/cluster_out/M132_C53'), (61, 'k=1', 'R15/cluster_out/M132_C61'),
                 (53, 'twisted', 'R15/cluster_out/M132_C53t'), (61, 'twisted', 'R15/cluster_out/M132_C61t'),
                 (61, 'twisted', 'R16/cluster_out/M132_C61t')]:
    for f in sorted((ROOT / 'rounds' / d).glob('*.txt')):
        RUNS.append((p, ch, str(f.relative_to(ROOT)), 0))


def parse_merge(text, which):
    """the which-th merge block of a census log: control, counts, first-fail histogram, survivors."""
    blocks = re.split(r'(?=slices present: )', text)[1:]
    if not blocks:
        return None
    b = blocks[which]
    m = re.match(r'slices present: (\d+) of (\d+)', b)
    pres, tot = int(m.group(1)), int(m.group(2))
    ctl = re.search(r'Killing grid points (\d+), all survive N_2\.\.N_12: (\w+)', b)
    tw = 'TWISTED' in b.split('\n')[1]
    hist = re.findall(r'after (N[\dN+]+)\s+survivors\s+(\d+)\s+Killing\s+(\d+)\s+non-Killing\s+(\d+)', b)
    ff = ast.literal_eval(re.search(r'\(None = survives all <= 30\): (\{.*\})', b).group(1))
    surv = [ast.literal_eval(s) for s in re.findall(r"^\s+(\{'gam'.*\})$", b, re.M)]
    nsurv = int(re.search(r'NON-KILLING SURVIVORS OF ALL ORDERS <= 30: (\d+)', b).group(1))
    nothel = int(re.search(r'of which NOT helical: (\d+)', b).group(1))
    return dict(present=pres, total=tot, kill=int(ctl.group(1)), ctl=ctl.group(2) == 'True', twisted=tw, hist=hist,
                ff=ff, surv=surv, nsurv=nsurv, nothel=nothel)


def parse_brief17(text):
    """brief/census.py's p = 17 output (a different format; non-sliced)."""
    ctl = re.search(r'positive control: (\d+) Killing grid points .*: (\w+)', text)
    nk12 = int(re.search(r'after N12: \d+ survivors, \d+ Killing, (\d+) non-Killing', text).group(1))
    ff = ast.literal_eval(re.search(r'first failing order -> count (\{.*\})', text).group(1))
    n = int(re.search(r'non-Killing survivors of ALL even orders up to 30: (\d+)', text).group(1))
    return dict(present=1, total=1, kill=int(ctl.group(1)), ctl=ctl.group(2) == 'True', twisted=False,
                hist=[('N12', 0, 0, str(nk12))], ff={str(k): v for k, v in ff.items()}, surv=[], nsurv=n, nothel=0)


allok = True
seen = {}
rows = []
for p, ch, f, which in RUNS:
    text = (ROOT / f).read_text()
    r = parse_brief17(text) if 'brief/census_p17' in f else parse_merge(text, which)
    if r is None:
        print('  (skipped: %s has no merge block; the job stopped before merging)' % f)
        continue
    if r['present'] != r['total']:
        print('  (skipped: %s has an incomplete merge, %d of %d slices)' % (f, r['present'], r['total']))
        continue
    assert r['twisted'] == (ch == 'twisted'), (f, ch)
    pred, note = predict(p)
    got = {(s['gam'], s['bet'], s['rho'], tuple(s['c'])) for s in r['surv']}
    assert len(got) == r['nsurv'] == len(r['surv'])
    exp_ = pred[ch]
    ok = got == exp_ and r['ctl'] and r['kill'] == (p - 1) ** 2 * p ** 2 and r['nothel'] == 0
    allok &= ok
    nk12 = int(r['hist'][-1][3])
    ff = {k: int(x) for k, x in r['ff'].items()}
    assert sum(ff.values()) == nk12, (f, ff, nk12)
    pass14 = nk12 - ff.get('14', 0)
    rand16 = pass14 - ff.get('16', 0) - len(got)
    rows.append((p, ch, nk12, pass14, len(got), rand16))
    print('p = %2d %-7s %s: control %s (%d = (p-1)^2 p^2: %s); nonK@N12 %d (model %d); pass N14 %d (model %.1f); '
          'random pass N16 %d (model %.2f); survivors %d, predicted %d: %s'
          % (p, ch, f.split('/')[-1], r['ctl'], r['kill'], r['kill'] == (p - 1) ** 2 * p ** 2, nk12, (p - 1) ** 2,
             pass14, nk12 / p, rand16, (pass14 - len(got)) / p, len(got), len(exp_), 'MATCH' if ok else 'MISMATCH'))
    if got != exp_:
        print('   got %s\n   predicted %s' % (sorted(got), sorted(exp_)))
    print('   P* mod %d: %s' % (p, note))
print()
done = {(r[0], r[1]) for r in rows}
for p in (13, 17, 29, 37, 41, 53, 61):
    for ch in ('k=1', 'twisted'):
        if (p, ch) not in done:
            print('no complete run at p = %d, chart %s' % (p, ch))
print('complete (prime, chart) pairs: %d of 14' % len(done))
print()
R14 = sum(r[3] - r[4] for r in rows); M14 = sum(r[2] / r[0] for r in rows)
R16 = sum(r[5] for r in rows); M16 = sum((r[3] - r[4]) / r[0] for r in rows)
print('totals over %d complete runs: random points passing N_14: %d (model %.1f); random passing N_16: %d (model %.1f)'
      % (len(rows), R14, M14, R16, M16))
print('every survivor of every complete run is exactly a predicted reduction of P*, every prediction met, controls '
      'True with (p-1)^2 p^2 Killing points:', allok)
sys.exit(0 if allok else 3)
