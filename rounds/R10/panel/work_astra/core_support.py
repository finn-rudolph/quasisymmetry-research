# Last updated 2026-11-22 16:27 by the Astra panelist
"""Read-only exact support count; no imports of repository caching code."""
import gzip, hashlib, json, resource, time

start = time.monotonic()
path = 'rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz'
with open(path, 'rb') as src:
    print('source_sha256', hashlib.file_digest(src, 'sha256').hexdigest())
d = json.load(gzip.open(path, 'rt'))
names = d['names']
pars = [names.index(n) for n in ('h0', 'g0', 's0')]
jets = [names.index(n) for n in ('s1v', 's2v', 'nr2', 'nr3', 'ni2')]
other = [i for i in range(len(names)) if i not in pars+jets]
for i in (0,1,2,3,4,5,6,8,9,17):
    f = d['stage10']['polys'][i]
    assert all(all(e[j] == 0 for j in other) for e,c in f)
    print('row', i, 'terms', len(f),
          'total_degree', max(sum(e[j] for j in pars+jets) for e,c in f),
          'jet_degree', max(sum(e[j] for j in jets) for e,c in f))
print('seconds', round(time.monotonic()-start,3),
      'peak_MiB', round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,1))
