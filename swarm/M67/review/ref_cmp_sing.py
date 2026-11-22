"""Referee of M67: compare Singular's vdims (output of swarm/M67/prior/sing_check.py, one '== p=<p> ...' header per
prime) with the census log's answers, point by point: listed and pair-hit points must agree on stage9, pair, tripA,
tripB and quad (quad = 0 where the census did not run it, as both triples were unit); non-hits must be absent from
the log and have pair vdim 0; every mirror must give the same vdims, without Singular errors.
usage: python3 swarm/M67/review/ref_cmp_sing.py SING_OUTPUT p:census_log [p:census_log ...]
Last updated 2026-11-22 14:33 by the referee of M67's census (Claude Opus 5.5)"""
import ast, re, sys
out = open(sys.argv[1]).read()
logs = dict(a.split(':', 1) for a in sys.argv[2:])
blocks = re.split(r'^== p=(\d+) .*$', out, flags=re.M)
n = bad = 0
for i in range(1, len(blocks), 2):
    p = blocks[i]; body = blocks[i + 1]
    cen = {}
    for l in open(logs[p]):
        if l.startswith('HIT '):
            pt = ast.literal_eval(re.match(r'HIT (\([^)]*\))', l).group(1)); cen[pt] = ast.literal_eval(l.split(') ', 1)[1])
    for l in body.splitlines():
        m = re.match(r'(listed|pairhit|nonhit) (\([^)]*\)) (\{[^}]*\}) \| mirror (\([^)]*\)) (\{[^}]*\}) \| same (\w+)', l)
        if not m: continue
        kind, pt, a, b, same = m.group(1), ast.literal_eval(m.group(2)), ast.literal_eval(m.group(3)), ast.literal_eval(m.group(5)), m.group(6)
        n += 1
        ok = same == 'True' and 'SINGULAR-ERRORS' not in l
        if kind == 'nonhit':
            ok &= pt not in cen and a['pair'] == 0
        else:
            r = cen[pt]
            for k in ('stage9', 'pair', 'tripA', 'tripB'):
                ok &= a[k] == r[k][1]
            ok &= a['quad'] == r.get('quad', ('unit', 0))[1]
        bad += not ok
        print(p, kind, pt, 'AGREE' if ok else 'DISAGREE', a)
print('points %d (each with its mirror), disagreements %d' % (n, bad))
