# Last updated 2026-11-23 02:50 by M75 (Claude Fable 5.2)
"""M75 route 1 on X41's chart D != 0: a linear-algebra proof over Q[r, z, A2] (exact, no Groebner basis).

The scaled rows of stage <= Lmax of the v_s0 = 0 kernel system (m75lib; s0 column dropped) are bilinear forms
sum_k N_ik(r, z, A2) * Y_k in the 'monomial unknowns' Y_k = (monomial in A3, A4, ...) * U_m; Y contains U1, U2, U3.
Fraction-free elimination of the higher monomials (pivot row P with entry p, other row R with entry c: R <- (p/g) R -
(c/g) P, g = gcd(p, c); then the polynomial content of the new row is removed) ends, at stage 11, in three rows that
involve U1, U2, U3 only (a triangular 3 x 3 matrix T over Q[r, z, A2]).

Soundness (necessary conditions only; pivots need not be units). Let C = the set of irreducible NON-UNIT factors of
all removed contents (chart units: rational constants, r, r+8, r+16, r-2, r-8, z). By induction every row produced is,
at a point b = (r, z, A2) of the chart where no element of C vanishes, a combination of the original rows with
coefficients that are regular at b. So a kernel point (b, A3.., U != 0) with C(b) != 0 satisfies T(b) U = 0, hence
det T(b) = 0. Therefore:   kernel over b  ==>  Bad(b) = 0,   Bad = det T * prod(C).
If Bad lies in Q[r, z], the v_s0 = 0 half is injective at EVERY background over every (r, z) of the chart off the
curve Bad = 0. Different elimination orders give different Bad's; a kernel needs all of them to vanish.

usage: macelim.py Lmax perm seed       perm: order of elimination of the U columns, e.g. 321 (U3 first); seed: 0 =
       smallest pivot, 0 < s < 10: random choice among the 3 smallest candidate rows; s >= 10: also a random order of
       the higher monomials and a choice among the 6 smallest candidates.
writes runs/macelim_L<Lmax>_<perm>_s<seed>.json: the irreducible factors of Bad (strings) and T."""
import sys, json, time, random
sys.path.insert(0, 'swarm/M75')
import mac, m75lib
S = m75lib.SNAMES
UNITS = {'r', 'r + 8', 'r + 16', 'r - 2', 'r - 8', 'z'}
def run(Lmax, perm='321', seed=0, verbose=True):
    c3, order, N = mac.build(Lmax)
    name = lambda k: '%s*U%d' % ('*'.join('%s^%d' % (S[3 + i], e) for i, e in enumerate(k[0]) if e) or '1', k[1] + 1)
    rnd = random.Random(seed)
    C = {}                                              # non-unit content factors: str -> poly
    def clean(row):
        row = {k: f for k, f in row.items() if not f.is_zero()}
        if not row: return row
        vals = sorted(row.values(), key=len); g = vals[0]
        for f in vals[1:]:
            if g.is_constant(): break
            g = g.gcd(f)
        if not g.is_constant():
            cf, fac = g.factor()
            for f, m in fac:
                if str(f) not in UNITS: C[str(f)] = f
            row = {k: f / g for k, f in row.items()}
        return row
    rows = [clean(dict(row)) for st, lab, row in N]
    hi = [k for k in order if any(k[0])]                # true monomials times U
    ucols = [k for k in order if not any(k[0])]
    ucols = [ucols[int(ch) - 1] for ch in perm]
    t0 = time.time(); ech = []; pivs = []
    hio = list(reversed(hi))
    if seed >= 10: rnd.shuffle(hio)                    # seed >= 10: random order of the higher monomials, random pivot rows
    for col in hio + ucols:
        cand = sorted((len(r[col]), r[col].total_degree(), i) for i, r in enumerate(rows) if col in r)
        if not cand: continue
        _, _, i = cand[0] if seed == 0 else rnd.choice(cand[:3] if seed < 10 else cand[:6])
        prow = rows.pop(i); piv = prow[col]
        ech.append((col, prow)); pivs.append((name(col), piv))
        new = []
        for r in rows:
            if col in r:
                c = r[col]; g = piv.gcd(c); a, b = piv / g, c / g
                keys = set(r) | set(prow); keys.discard(col)
                r = clean({k: a * r.get(k, 0 * piv) - b * prow.get(k, 0 * piv) for k in keys})
            if r: new.append(r)
        rows = new
    T = [(col, prow) for col, prow in ech if not any(col[0])]
    full = all(all(not any(k[0]) for k in prow) for col, prow in T) and len(T) == 3
    if verbose:
        print('Lmax=%d perm=%s seed=%d: %d columns, %d echelon rows (%d left over), %.1fs; pure-U rows: %d, triangular 3x3: %s' % (
            Lmax, perm, seed, len(order), len(ech), len(rows), time.time() - t0, len(T), full), flush=True)
    bad = dict(C)
    diag = []
    for col, prow in T:
        cf, fac = prow[col].factor()
        diag.append((name(col), [str(f) for f, m in fac]))
        for f, m in fac:
            if str(f) not in UNITS: bad[str(f)] = f
    return dict(full=full, bad=bad, contents=C, diag=diag, T=T, name=name, c3=c3, ech=ech, pivs=pivs)
if __name__ == '__main__':
    Lmax, perm, seed = int(sys.argv[1]), sys.argv[2], int(sys.argv[3])
    R = run(Lmax, perm, seed)
    vars_of = lambda f: [n for n, d in zip(['r', 'z', 'A2'], f.degrees()) if d]
    print('non-unit content factors removed: %d; diagonal of T: %s' % (len(R['contents']), [(n, [s[:60] for s in fs]) for n, fs in R['diag']]))
    for s, f in sorted(R['bad'].items(), key=lambda kv: (kv[1].total_degree(), kv[0])):
        print('  bad factor: deg %d, %d terms, variables %s, in contents: %s: %s' % (f.total_degree(), len(f), vars_of(f), s in R['contents'], s[:100]))
    json.dump({'Lmax': Lmax, 'perm': perm, 'seed': seed, 'full': R['full'], 'bad': sorted(R['bad']),
               'T': [{R['name'](k): str(f) for k, f in prow.items()} for col, prow in R['T']]},
              open('swarm/M75/runs/macelim_L%d_%s_s%d.json' % (Lmax, perm, seed), 'w'))
