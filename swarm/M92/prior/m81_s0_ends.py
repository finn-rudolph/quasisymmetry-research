"""M92 prior-art check: where M81's real arcs of E_T(R) reach s = 0, and whether q stays away from 0 there.

Reads M81's arc records (arcs.py output; the cluster run ARCS = job 30244094, swarm/M81/scratch/cl/arcs_all_sd0.jsonl,
785 MB, not in git; the local D_ell run swarm/M81/scratch/arcs_dell.jsonl; both stop when g, s or h changes sign or
drops below 1e-7: end 'gsh_zero'). For every half-arc that ends with s -> 0 it prints the end (h, g, s), g (g - 4h)
(D_ell,0 when > 0), and q = v_P - 4 h s at the last kept points that carry v (v = (q + 4hs, -q + (g - 4h) s)), with
q / s. A real point of E_A would show q tending to a non-zero value (q / s blowing up); q / s bounded means the arc
meets s = 0 on the locus q = 0 (not E_A). Float64, M81's numerical arcs (uncertified).
Also listed: half-arcs that end otherwise (step failure: scaled condition above about 1e9; |X| large; MAXSTEPS) at
|s| < 0.05 with |g| > 0.01: M70's kernel form degenerates near s = 0 where q != 0 (cond ~ s^-4, ea_limits.py), so an arc
running into a real E_A point would end by step failure, not by 'gsh_zero'.
usage: m81_s0_ends.py ARCS.jsonl [...]
"""
import sys, json, collections
for fn in sys.argv[1:]:
    ends = collections.Counter(); zero = collections.Counter(); rows = []; other = []
    with open(fn) as f:
        for line in f:
            r = json.loads(line)
            for d in ('plus', 'minus'):
                a = r.get(d)
                if not isinstance(a, dict):
                    continue
                ends[a.get('end')] += 1
                L = a['last']
                if a.get('end') in ('stepfail', 'large', 'maxsteps') and abs(L['s']) < 0.05 and abs(L['g']) > 1e-2:
                    kv = [k for k in a.get('keep', []) if k.get('v') is not None]
                    if kv:
                        k = kv[-1]
                        q = k['v'][0] - 4 * k['h'] * k['s']
                        other.append((r['index'], d, a['end'], L['h'], L['g'], L['s'], L['g'] * (L['g'] - 4 * L['h']),
                                      L.get('maxabs', 0), k['s'], q, q / k['s']))
                if a.get('end') != 'gsh_zero':
                    continue
                which = min((abs(L['h']), 'h'), (abs(L['g']), 'g'), (abs(L['s']), 's'))[1]
                zero[which] += 1
                if which != 's':
                    continue
                kv = [k for k in a.get('keep', []) if k.get('v') is not None]
                qs = []
                for k in kv[-2:]:
                    q = k['v'][0] - 4 * k['h'] * k['s']
                    qs.append((k['s'], q, q / k['s']))
                rows.append((r['index'], d, L['h'], L['g'], L['s'], L['g'] * (L['g'] - 4 * L['h']), L.get('maxabs', 0), qs))
    print('%s: half-arc ends %s; gsh_zero by coordinate %s' % (fn, dict(ends), dict(zero)))
    nbig = 0
    for idx, d, h, g, s, dell0, mx, qs in rows:
        ratio = [x[2] for x in qs]
        if qs and abs(qs[-1][2]) > 1e3:
            nbig += 1
        print('  %6d %-5s end (h, g, s) = (%.5f, %.5f, %.1e)  g(g-4h) = %+.3f  |X| %.2e  last kept (s, q, q/s): %s' % (
            idx, d, h, g, s, dell0, mx, ', '.join('(%.1e, %.2e, %.3g)' % x for x in qs)))
    print('  s -> 0 ends: %d; with |q/s| > 1e3 at the last kept point (candidate real E_A): %d' % (len(rows), nbig))
    print('  other ends (stepfail, large, maxsteps) with |s| < 0.05 and |g| > 0.01 at the end: %d' % len(other))
    for o in sorted(other, key=lambda o: abs(o[5])):
        print('    %6d %-5s %-8s end (h, g, s) = (%.5f, %.5f, %.1e)  g(g-4h) = %+.3f  |X| %.2e  last kept with v: s=%.1e q=%.3e q/s=%.3g' % o)
