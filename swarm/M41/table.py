"""M41: one row per census (part, point set, prime, stage) from census outputs: points, expected, hits, NOANS, errors,
share of sampled points with the generic stage-9 degree (338 for (ii-a), 536 for (i)).
usage (repository root): python swarm/M41/table.py FILE...   (slab files of one census are merged)"""
import sys, json, re, collections
groups = collections.defaultdict(list)
for f in sys.argv[1:]:
    groups[re.sub(r'\.\d+-of-\d+\.txt$', '', f.split('/')[-1])].append(f)
print('| census | p | points | hits | NOANS | err | deg9 generic |')
print('|---|---|---|---|---|---|---|')
for g in sorted(groups, key=lambda s: (re.sub(r'_p\d+.*', '', s), int(re.search(r'_p(\d+)', s).group(1)))):
    seen, hits, noans, err, d9, d9g = set(), [], 0, 0, 0, 0
    part = g.split('_')[0]
    gen = {'iia': '338', 'i': '536'}.get(part)
    for f in groups[g]:
        for line in open(f):
            try:
                r = json.loads(line)
            except ValueError:
                continue
            pt = tuple(r['pt'])
            if pt in seen:
                continue
            seen.add(pt)
            if 'err' in r:
                err += 1
                continue
            v = set(r['res'].values())
            if 'NOT' in v:
                hits.append(pt)
            elif 'NOANS' in v:
                noans += 1
            if 'deg9' in r:
                m = re.search(r'vdim (\d+)', r['deg9'])
                if m:
                    d9 += 1
                    d9g += (m.group(1) == gen)
    p = int(re.search(r'_p(\d+)', g).group(1))
    print('| %s | %d | %d | %s | %d | %d | %s |' % (re.sub(r'_p\d+', '', g), p, len(seen),
          len(hits) if len(hits) > 6 else (', '.join(map(str, hits)) or '0'), noans, err,
          '%d/%d' % (d9g, d9) if d9 else '-'))
