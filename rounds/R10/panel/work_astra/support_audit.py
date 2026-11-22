# Last updated 2026-11-22 16:27 by the Astra panelist
"""Small diagnostic: guarded Laurent-unit cancellations in X38's full support.

No decisions of AX are made; retained rows include the full coefficient identity.
All output goes to stdout. Run with PYTHONDONTWRITEBYTECODE=1, one thread,
taskset -c 16, ulimit -v 2000000. Arguments: optional core path, time cap.
"""
import sys, time, pickle, json, hashlib, resource, heapq

start = time.monotonic()
source = sys.argv[1] if len(sys.argv) > 1 else 'swarm/X38/work/core11.pkl'
cap = float(sys.argv[2]) if len(sys.argv) > 2 else 120.0
support = 'swarm/X38/work/l11_w2,1,3,2,5,1.supp'
D = pickle.load(open(source, 'rb'))
P = int(D['p'])
names = D['names']
params = D['params']
assert params == ['t', 'u', 'v']
ix = [i for i, n in enumerate(names) if n not in params]
ip = [names.index(n) for n in params]
polys = []
for raw in D['polys']:
    out = {}
    for m, c in raw.items():
        e = tuple(m[i] for i in ix) + (0,)
        a = tuple(m[i] for i in ip)
        c = int(c) % P
        if c:
            out.setdefault(e, {})[a] = c
    polys.append(out)
z = (0,) * (len(ix) + 1)
zt = z[:-1] + (1,)
polys.append({zt: {(1, 1, 1): 1}, z: {(0, 0, 0): P-1}})
S = json.load(open(support))['support']
assert len(S) == len(polys)
rows_by_mon = {}
nc = 0
for i, cofs in enumerate(S):
    for e in cofs:
        for m, cf in polys[i].items():
            r = tuple(a+b for a, b in zip(e, m))
            assert nc not in rows_by_mon.setdefault(r, {})
            rows_by_mon[r][nc] = cf
        nc += 1
rows_by_mon.setdefault(z, {})[nc] = {(0, 0, 0): P-1}
rows = list(rows_by_mon.values())
cols = [set() for _ in range(nc+1)]
for r, row in enumerate(rows):
    for c in row:
        cols[c].add(r)
del D, polys, rows_by_mon
print('source', source, 'prime', P, flush=True)
with open(source, 'rb') as src:
    digest = hashlib.file_digest(src, 'sha256').hexdigest()
print('source_sha256', digest, flush=True)
print('support_sha256', hashlib.sha256(open(support, 'rb').read()).hexdigest(), flush=True)
print('initial', {'rows': len(rows), 'columns': nc,
      'entries': sum(len(r) for r in rows),
      'coefficient_terms': sum(len(v) for r in rows for v in r.values()),
      'monomial_entries': sum(len(v)==1 for r in rows for c,v in r.items() if c!=nc)}, flush=True)

heap = []
active = set(range(nc))
def push(r, c):
    if c in active and c in rows[r] and len(rows[r][c]) == 1:
        heapq.heappush(heap, ((len(rows[r])-1)*(len(cols[c])-1), r, c))
for r, row in enumerate(rows):
    for c in row:
        push(r,c)
work = 0
pivots = 0
reason = 'no Laurent-unit entry'
class Budget(Exception):
    pass
try:
    while heap:
        if time.monotonic()-start > cap:
            reason = 'time cap'
            break
        oldscore,r,c = heapq.heappop(heap)
        if c not in active or c not in rows[r] or len(rows[r][c]) != 1:
            continue
        score = (len(rows[r])-1)*(len(cols[c])-1)
        if score > oldscore:
            push(r,c)
            continue
        ep, cp = next(iter(rows[r][c].items()))
        inv = pow(cp, -1, P)
        pr = {j:{tuple(a-b for a,b in zip(e,ep)):v*inv%P for e,v in f.items()}
              for j,f in rows[r].items() if j != c}
        updates = []
        for rr in sorted(cols[c]-{r}):
            mult = rows[rr][c]
            nr = {}
            for j, f in pr.items():
                work += len(mult)*len(f)
                if work > 8000000:
                    raise Budget('8M coefficient products')
                q = dict(rows[rr].get(j, {}))
                for e1,v1 in mult.items():
                    for e2,v2 in f.items():
                        e = tuple(a+b for a,b in zip(e1,e2))
                        q[e] = (q.get(e,0)-v1*v2) % P
                q = {e:v for e,v in q.items() if v}
                if len(q) > 6000:
                    raise Budget('6000 terms in one entry')
                nr[j] = q
            updates.append((rr,nr))
        for rr,nr in updates:
            del rows[rr][c]
            for j,q in nr.items():
                if q:
                    rows[rr][j] = q
                    cols[j].add(rr)
                else:
                    rows[rr].pop(j,None)
                    cols[j].discard(rr)
            for j in rows[rr]:
                push(rr,j)
        for j in rows[r]:
            cols[j].discard(r)
        rows[r] = {}
        cols[c].clear()
        active.remove(c)
        pivots += 1
        if pivots % 100 == 0:
            print('progress', pivots, 'seconds', round(time.monotonic()-start,2), flush=True)
except Budget as exc:
    reason = str(exc)

print('final', {'pivots':pivots, 'rows':sum(bool(r) for r in rows),
      'columns':len(active), 'entries':sum(len(r) for r in rows),
      'coefficient_terms':sum(len(v) for r in rows for v in r.values()),
      'monomial_entries':sum(len(v)==1 for r in rows for c,v in r.items() if c!=nc),
      'coefficient_products':work, 'stop':reason,
      'seconds':round(time.monotonic()-start,3),
      'peak_MiB':round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,1)}, flush=True)
