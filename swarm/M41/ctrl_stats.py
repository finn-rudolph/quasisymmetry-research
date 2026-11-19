"""M41: statistics of the positive control (census of the (ii-b) stage-9 line g0 = -16 h0 at many primes).
usage (repository root): python swarm/M41/ctrl_stats.py [swarm/M41/runs/ctrl]
Prints, per prime, the hits (h0 values) and checks that each output covers all h0 in F_p^*; then the fraction of primes
with a hit (all, p = 1 mod 4, p = 3 mod 4) and the mean number of hits per prime (Chebotarev: mean number of F_p-roots
= number of Galois orbits of the exceptional set)."""
import sys, os, json, glob, re
d = sys.argv[1] if len(sys.argv) > 1 else 'swarm/M41/runs/ctrl'
rows = []
for f in sorted(glob.glob(os.path.join(d, 'iib_line_p*.txt')), key=lambda f: int(re.search(r'p(\d+)', f).group(1))):
    p = int(re.search(r'p(\d+)', f).group(1))
    pts, hits, bad = set(), [], 0
    for line in open(f):
        r = json.loads(line)
        pts.add(r['pt'][0])
        if 'err' in r or 'NOANS' in r['res'].values():
            bad += 1
        elif 'NOT' in r['res'].values():
            hits.append(r['pt'][0])
    complete = len(pts) == p - 1
    rows.append((p, sorted(hits), complete, bad))
done = [r for r in rows if r[2] and r[3] == 0]
print('primes done: %d (incomplete or with errors: %s)' % (len(done), [r[0] for r in rows if not (r[2] and r[3] == 0)]))
for cls in (None, 1, 3):
    sel = [r for r in done if cls is None or r[0] % 4 == cls]
    if sel:
        print('%s: %d primes, with hits %d (%.2f), mean hits %.2f, pairs +-h: %s' % (
            'all' if cls is None else 'p=%d mod 4' % cls, len(sel), sum(1 for r in sel if r[1]),
            sum(1 for r in sel if r[1]) / len(sel), sum(len(r[1]) for r in sel) / len(sel),
            all(sorted(r[1]) == sorted((r[0] - h) % r[0] for h in r[1]) for r in sel)))
print('hits per prime:', ' '.join('%d:%s' % (r[0], ','.join(map(str, r[1]))) for r in done if r[1]))
