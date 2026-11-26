"""M104 calibration tool: the two weights of a plane-sized weighted F4 run (Kummer substitution, K70), from a row
statistic and a few short runs on generic in-plane lines:
  the SCALE k of the unknowns against the parameters (unknown exponents x k; parameters keep weight 1): the row
      statistic lambda* (below) gives K = ceil(lambda*), and the runs compare k = 1 with k = K;
  the GUARD WEIGHT g of the Rabinowitsch variables (guard exponents x g): runs with g = 1, 2, 4, 8, doubled further
      while the heaviest weight tried is the best (the optimum was 1 on ET0, 2 on Z_0, 4 on (i), >= 8 on (ii-a)'s
      chart AN, and the curve is not always convex: (ii-a) had g = 2 worse than both 1 and 4).
Every variant is a Kummer substitution of the input, so a [1] of any variant is a [1] of the input (fact 7ec0b7a5;
guards and parameters included). The tool reads costs; it decides nothing.
Last updated 2026-11-26 15:13 by lane M104 (Claude Opus 5.5)

usage: swarm/sw run <ID> swarm/M104/cal104.py IN.ms --par t[,u] --guard zg0[,zg1] [options]
  IN.ms            msolve input (strict format) of a line (one parameter) or a plane (two parameters), in the weighting
                   to start from; each unknown's current weight is read off as the gcd of its exponents
  --par P1[,P2]    the parameters (weight 1 throughout)
  --guard Z[,Z2]   the guard (Rabinowitsch) variables
  --line a,b,c,d   plane input only: restrict to (P1, P2) = (a + b t, c + d t), t written in P1's slot, P2 dropped;
                   repeatable; 'random' draws a, b, c, d (seed --seed); default: one random line. A line on which an
                   equation becomes a non-zero constant (a guard locus) is refused (exit 2).
  --scales 1,K     scales to try (default: 1 and K = ceil(lambda*); 1 and 2 if K = 1)
  --guards 1,2,4,8 guard weights to try (default; 'M' = the median unknown weight at the chosen scale); then doubled
                   while the heaviest tried is the best (at most 64; --no-extend: not)
  --grid           every (scale, guard) pair; default: two stages (the scales at guard 1, then the guard weights at
                   the scale with the least CPU, and at every scale within 15 % of it)
  --mode g1 --threads 4 --pairs 0 --linalg 44 --timeout 600 --cap 2.6    msolve settings: calibrate in the mode of the
                   plane run (K60: rankings change with the pair cap -m)
  --slack 3        a variant is stopped at slack x the best wall time so far on its line (at least 60 s): it is
                   then reported as unfinished ('>'), never ranked ahead of a finished one; 0 = only --timeout
  --out DIR        inputs, logs, results.jsonl (default swarm/M104/scratch/cal/<tag>)
  --tag NAME       default: the input's basename
  --dry            profile, write the line inputs and variants, no runs
  --noguard        diagnostic after the pick: the same scale with the guard rows dropped ('g=inf'; never picked)
  --write k,g      write IN itself (the plane) at scale k, guard weight g into DIR/<tag>_k<k>_g<g>.ms (lint + sha256);
                   'pick' = the weights the runs picked
Prints the weights read off, lambda* and the rows that set it, the guard rows, a table per line (k, g, answer, wall
s, CPU s, GB, closing degree, zero reductions, rounds) and the pick: least CPU summed over the lines among the
variants finished on every line. Exit 3 if on some line no variant finished.

The row statistic (prior-art check, swarm/M104/PRIOR_ART.md item 3): for an equation f without guard variables, with
terms at (U, P) = (unknown degree as written, parameter degree), lambda_c(f) is the least lambda >= 0 beyond which
the top form of lambda U + P lies in U = U_max (the highest-unknown-degree terms); lambda* = max_f lambda_c(f).
"""
import argparse, json, os, random, re, statistics, subprocess, sys, time
from fractions import Fraction
from math import ceil, gcd
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, ROOT)
from qslib import msolve

TOT = re.compile(r'totals: (\d+) rounds, (\d+) pairs selected, (\d+) new, (\d+) zero reductions, F4 real (\S+) s, '
                 r'cpu (\S+) s, max degree (\d+)')


def lam_c(pts):
    Um = max(u for u, _ in pts)
    Pt = max(p for u, p in pts if u == Um)
    best = Fraction(0)
    for u, p in pts:
        if u < Um and p > Pt:
            best = max(best, Fraction(p - Pt, Um - u))
    return best


def profile(polys, unk, par, guard):
    """lambda_c of every equation without guard variables; the guard rows' shapes."""
    rows, grows = [], []
    for i, f in enumerate(polys):
        terms = list(f.keys())
        if any(e[j] for e in terms for j in guard):
            gdeg = max(sum(e[j] for j in guard) for e in terms)
            grows.append((i, gdeg, max(sum(e[j] for j in unk) for e in terms),
                          max(sum(e[j] for j in par) for e in terms), len(terms)))
            continue
        pts = sorted({(sum(e[j] for j in unk), sum(e[j] for j in par)) for e in terms})
        if any(u for u, _ in pts):
            rows.append((i, lam_c(pts)))
    return rows, grows


def restrict(polys, names, p, i1, i2, a, b, c, d):
    """(P1, P2) = (a + b t, c + d t) mod p; t in P1's slot, P2 dropped. Returns (polys, names)."""
    def pw(lin, n):
        out = [[1]]
        for _ in range(n):
            q = out[-1]
            r = [0] * (len(q) + 1)
            for k, x in enumerate(q):
                r[k] = (r[k] + x * lin[0]) % p
                r[k + 1] = (r[k + 1] + x * lin[1]) % p
            out.append(r)
        return out
    m1 = max((e[i1] for f in polys for e in f), default=0)
    m2 = max((e[i2] for f in polys for e in f), default=0)
    A, B = pw((a % p, b % p), m1), pw((c % p, d % p), m2)
    keep = [j for j in range(len(names)) if j != i2]
    pos1 = keep.index(i1)
    new = []
    for f in polys:
        groups = {}
        for e, co in f.items():
            key = tuple(e[j] for j in keep if j != i1)
            groups.setdefault(key, []).append((e[i1], e[i2], co))
        g = {}
        for key, lst in groups.items():
            uni = {}
            for x, y, co in lst:
                ax, by = A[x], B[y]
                for k1, u1 in enumerate(ax):
                    if not u1:
                        continue
                    cu = co * u1 % p
                    for k2, u2 in enumerate(by):
                        if u2:
                            uni[k1 + k2] = (uni.get(k1 + k2, 0) + cu * u2) % p
            for deg, co in uni.items():
                if co:
                    e2 = list(key)
                    e2.insert(pos1, deg)
                    g[tuple(e2)] = co
        new.append(g)
    return new, [names[j] for j in keep]


def kummer(polys, K, p):
    out = []
    for f in polys:
        d = {}
        for e, co in f.items():
            e2 = tuple(x * K.get(j, 1) for j, x in enumerate(e))
            d[e2] = (d.get(e2, 0) + co) % p
        out.append(d)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('inp'); ap.add_argument('--par', required=True); ap.add_argument('--guard', required=True)
    ap.add_argument('--line', action='append', default=[]); ap.add_argument('--seed', type=int, default=104)
    ap.add_argument('--scales', default=''); ap.add_argument('--guards', default='1,2,4,8')
    ap.add_argument('--no-extend', dest='extend', action='store_false')
    ap.add_argument('--grid', action='store_true')
    ap.add_argument('--mode', default='g1'); ap.add_argument('--threads', type=int, default=4)
    ap.add_argument('--pairs', type=int, default=0); ap.add_argument('--linalg', type=int, default=44)
    ap.add_argument('--timeout', type=float, default=600); ap.add_argument('--cap', type=float, default=2.6)
    ap.add_argument('--slack', type=float, default=3.0)
    ap.add_argument('--out', default=''); ap.add_argument('--tag', default='')
    ap.add_argument('--dry', action='store_true'); ap.add_argument('--write', default='')
    ap.add_argument('--noguard', action='store_true')
    a = ap.parse_args()
    tag = a.tag or os.path.basename(a.inp).rsplit('.', 1)[0]
    out = a.out or os.path.join(HERE, 'scratch', 'cal', tag)
    os.makedirs(out, exist_ok=True)
    P = msolve.parse_input(open(a.inp).read(), a.inp)
    assert P.report.ok, P.report.summary()
    names, p = list(P.variables), P.char
    par = [names.index(v) for v in a.par.split(',')]
    guard = [names.index(v) for v in a.guard.split(',')]
    unk = [j for j in range(len(names)) if j not in par and j not in guard]
    w = {}
    for j in unk:
        gg = 0
        for f in P.polys:
            for e in f:
                gg = gcd(gg, e[j])
        w[j] = gg or 1
    print('%s: %d equations, prime %d; unknowns (weight read off) %s; parameters %s; guards %s'
          % (os.path.basename(a.inp), len(P.polys), p, ' '.join('%s:%d' % (names[j], w[j]) for j in unk),
             [names[j] for j in par], [names[j] for j in guard]))
    rows, grows = profile(P.polys, unk, par, guard)
    lstar = max(lc for _, lc in rows)
    K = max(1, ceil(lstar))
    top = [i for i, lc in rows if lc == lstar]
    print('lambda* = %s (%.3g), set by equation(s) %s; lambda_c distribution %s; K = ceil(lambda*) = %d'
          % (lstar, float(lstar), top, sorted(set('%.3g' % float(lc) for _, lc in rows), key=float), K))
    for i, gd, ud, pd, nt in grows:
        print('guard row %d: guard degree %d, unknown degree %d (as written), parameter degree %d, %d terms'
              % (i, gd, ud, pd, nt))
    scales = [int(x) for x in a.scales.split(',')] if a.scales else sorted({1, K if K > 1 else 2})

    # line inputs
    lines = []
    if len(par) == 1:
        lines.append(('L0', 'the input', P.polys, names))
    else:
        rng = random.Random(a.seed)
        specs = a.line or ['random']
        for n, s in enumerate(specs):
            if s == 'random':
                cf = [rng.randrange(1, p) for _ in range(4)]
            else:
                cf = [int(x) for x in s.split(',')]
            pl, nm = restrict(P.polys, names, p, par[0], par[1], *cf)
            bad = [i for i, f in enumerate(pl) if f and all(not any(e) for e in f)]
            if bad:
                print('line %s: equations %s become non-zero constants (a guard locus): not a generic line' % (cf, bad))
                sys.exit(2)
            pl = [f for f in pl if f]
            lines.append(('L%d' % n, '(%s, %s) = (%d + %d t, %d + %d t)' % (names[par[0]], names[par[1]], *cf), pl, nm))
    lpar = lambda nm: [nm.index(names[par[0]])]

    def variant(polys, nm, k, g):
        Kmap = {nm.index(names[j]): k for j in unk}
        Kmap.update({nm.index(names[j]): g for j in guard})
        return kummer(polys, Kmap, p)

    def wmedian(k):
        return int(statistics.median_low([w[j] * k for j in unk]))

    res = {}   # (line, k, g) -> dict
    best_wall = {}

    def run(L, k, g):
        lname, desc, pl, nm = L
        key = (lname, k, g)
        if key in res:
            return res[key]
        fn = os.path.join(out, '%s_%s_k%d_g%s.ms' % (tag, lname, k, g if g else 'inf'))
        if g:
            info = msolve.write_input(fn, variant(pl, nm, k, g), p, variables=nm, keep_unused=True)
        else:   # diagnostic: the guard rows dropped (guard weight 'infinite')
            gi = {nm.index(names[j]) for j in guard}
            kv = [j for j in range(len(nm)) if j not in gi]
            pl0 = [{tuple(e[j] for j in kv): co for e, co in f.items()} for f in variant(pl, nm, k, 1)
                   if not any(e[j] for e in f for j in gi)]
            info = msolve.write_input(fn, pl0, p, variables=[nm[j] for j in kv], keep_unused=True)
        if a.dry:
            res[key] = dict(line=lname, k=k, g=g, status='written', file=fn)
            return res[key]
        tmo = a.timeout
        if a.slack and lname in best_wall:
            tmo = min(tmo, max(60.0, a.slack * best_wall[lname]))
        log = fn[:-3] + '.log'
        r = msolve.run_msolve(fn, fn[:-3] + '.answer', timeout=tmo, mode=a.mode, threads=a.threads, linalg=a.linalg,
                              max_pairs=a.pairs, verbose=2, log_path=log, max_rss_gb=a.cap)
        prof = subprocess.run([sys.executable, os.path.join(ROOT, 'swarm', 'M88', 'cluster', 'f4prof.py'), log,
                               '--bin', '60'], capture_output=True, text=True).stdout
        m = TOT.search(prof)
        ok = bool(r.answer.ok)
        d = dict(time=time.strftime('%m-%d %H:%M'), tag=tag, line=lname, desc=desc, k=k, g=g, file=os.path.basename(fn),
                 sha256=r.input_sha256, status=r.answer.status, unit=bool(ok and r.answer.is_unit), finished=ok,
                 wall=round(r.seconds, 1), timeout=tmo, gb=round((r.max_rss_kb or 0) / 1048576, 2),
                 cpu=float(m.group(6)) if m else None, deg=int(m.group(7)) if m else None,
                 zero=int(m.group(4)) if m else None, rounds=int(m.group(1)) if m else None,
                 mode=a.mode, threads=a.threads, pairs=a.pairs, linalg=a.linalg, build=r.summary())
        with open(os.path.join(out, 'results.jsonl'), 'a') as fh:
            fh.write(json.dumps(d, default=str) + '\n')
        with open(fn[:-3] + '.f4prof.txt', 'w') as fh:
            fh.write(r.summary() + '\n' + prof)
        if ok and not d['unit'] and g:
            print('!! %s k=%d g=%d: NON-UNIT answer (%s): not sound under -l 44; rerun with -l 2 before believing it'
                  % (lname, k, g, r.answer.status))
        if ok:
            best_wall[lname] = min(best_wall.get(lname, 1e18), r.seconds)
        print('  %-3s k=%-2d g=%-3s %-9s wall %7.1f  cpu %7s  %5.2f GB  deg %-4s zero %-7s rounds %s'
              % (lname, k, g if g else 'inf', 'UNIT' if d['unit'] else ('NONUNIT' if ok else 'unfinished'), r.seconds,
                 ('%.0f' % d['cpu']) if d['cpu'] is not None else '-', d['gb'], d['deg'], d['zero'], d['rounds']),
              flush=True)
        res[key] = d
        return d

    for L in lines:
        pl, nm = L[2], L[3]
        lr, _ = profile(pl, [nm.index(names[j]) for j in unk], lpar(nm), [nm.index(names[j]) for j in guard])
        print('%s %s: %d equations, lambda* = %s' % (L[0], L[1], len(pl), max(lc for _, lc in lr)))

    def gw_list(k):
        gs = []
        for x in a.guards.split(','):
            v = wmedian(k) if x == 'M' else int(x)
            if v not in gs:
                gs.append(v)
        return gs

    def score(k, g):
        ds = [res.get((L[0], k, g)) for L in lines]
        if any(d is None or not d.get('finished') for d in ds):
            return None
        return sum(d['cpu'] if d['cpu'] is not None else d['wall'] * a.threads for d in ds)

    if a.grid:
        for k in scales:
            for g in gw_list(k):
                for L in lines:
                    run(L, k, g)
    else:
        for k in scales:
            for L in lines:
                run(L, k, 1)
        sc = {k: score(k, 1) for k in scales}
        fin = [k for k in scales if sc[k] is not None]
        kb = min(fin, key=lambda k: sc[k]) if fin else max(scales)
        kss = [k for k in fin if sc[k] <= 1.15 * sc[kb]] if fin else [kb]   # ties (within 15 %): both go on
        print('stage 1: scale(s) %s (CPU summed over lines: %s)' % (kss, {k: sc[k] for k in scales}))
        for kb in kss:
            for g in gw_list(kb):
                for L in lines:
                    run(L, kb, g)
            while a.extend:
                tried = sorted(g for (_, k, g) in res if k == kb and g)
                sc2 = {g: score(kb, g) for g in tried}
                fin2 = [g for g in tried if sc2[g] is not None]
                if not fin2 or min(fin2, key=lambda g: sc2[g]) != tried[-1] or tried[-1] >= 64:
                    break
                print('extending: at scale %d the heaviest guard weight tried (%d) is the best; trying %d'
                      % (kb, tried[-1], 2 * tried[-1]))
                for L in lines:
                    run(L, kb, 2 * tried[-1])
    if a.dry:
        print('dry run: inputs in %s' % out)
        pick = None
    else:
        allk = sorted({(k, g) for (_, k, g) in res if g})
        sc = {kg: score(*kg) for kg in allk}
        fin = [kg for kg in allk if sc[kg] is not None]
        print('summary (CPU s summed over %d line(s); "-" = unfinished on some line):' % len(lines))
        for kg in allk:
            print('  k=%-2d g=%-2d %s' % (kg[0], kg[1], ('%.0f' % sc[kg]) if sc[kg] is not None else '-'))
        pick = min(fin, key=lambda kg: sc[kg]) if fin else None
        base = sc.get((1, 1))
        if pick:
            print('PICK: scale %d, guard weight %d (CPU %.0f s%s); lambda* = %s; median unknown weight at the pick %d'
                  % (pick[0], pick[1], sc[pick], ('; %.2fx against k=1 g=1' % (base / sc[pick])) if base else '',
                     lstar, wmedian(pick[0])))
        else:
            print('PICK: none (no variant finished on every line)')
    if a.noguard and not a.dry:
        k0 = pick[0] if pick else max(scales)
        print('diagnostic: the guard rows dropped (guard weight "infinite"; a [1] here holds on the guard locus too, a '
              'non-unit answer under -l 44 is not sound and only says that the guard is needed):')
        for L in lines:
            run(L, k0, 0)
    if a.write:
        if a.write == 'pick':
            if not pick:
                sys.exit(3)
            k, g = pick
        else:
            k, g = (int(x) for x in a.write.split(','))
        fn = os.path.join(out, '%s_k%d_g%d.ms' % (tag, k, g))
        Kmap = {j: k for j in unk}
        Kmap.update({j: g for j in guard})
        msolve.write_input(fn, kummer(P.polys, Kmap, p), p, variables=names, keep_unused=True)
        import hashlib
        print('wrote %s (scale %d, guard weight %d) sha256 %s' % (fn, k, g, hashlib.sha256(open(fn, 'rb').read()).hexdigest()))
    if not a.dry and any(not any(d.get('finished') for (ln, _, _), d in res.items() if ln == L[0]) for L in lines):
        sys.exit(3)


if __name__ == '__main__':
    main()
