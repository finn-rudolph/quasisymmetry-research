"""Independent snapshot checks from the repository root via swarm/sw run X230.
Requires the stock check and the retained X230 profile. No imports of lane/checker code.
"""
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re

p = Path('lean-pressure')
s = p/'scratch/X230'
w = p/'.lake/check'
files = sorted((p/'QS').rglob('*.lean'))
mods = ['QS'] + ['.'.join(f.relative_to(p).with_suffix('').parts) for f in files if 'Tests' not in f.parts]
assert not (p/'comparator.json').exists()
print('sources, audited, module list SHA256', len(files)+1, len(mods), sha256(('\n'.join(mods)+'\n').encode()).hexdigest())
for file in (w/'Axioms.lean', s/'profile.lean', s/'cache.lean'):
    code = file.read_text()
    assert code.startswith('import Lean\n' + ''.join('import '+m+'\n' for m in mods) + '\nopen Lean')
    assert re.findall(r'^  for m in \("(.*)"\.splitOn', code, re.M) == [r'\n'.join(mods)]
    assert code.count('liftCoreM (collectAxioms n)') == 1
    print(file.name, sha256(code.encode()).hexdigest())

raw = (w/'axioms.out').read_bytes()
assert raw == (s/'profile.out').read_bytes()
print('matched bytes, SHA256', len(raw), sha256(raw).hexdigest())
owners = defaultdict(set)
ax = {}
roots = {}
counts = Counter()
allowed = {'propext', 'Classical.choice', 'Quot.sound'}
last = None
for line in raw.decode().splitlines():
    kind, *values = line.split('\t')
    if kind == 'AX':
        m, n, a = values
        a = set(a.split(',')) if a else set()
        assert a <= allowed | ({'sorryAx'} if m.startswith(('QS.Lib.', 'QS.Proofs.')) else set())
        assert m not in owners[n] and (n not in ax or ax[n] == a)
        owners[n].add(m)
        ax[n] = a
        counts[m] += 1
        last = n
    else:
        n, v = values
        assert kind == 'PROOF' and n == last and n not in roots
        roots[n] = v.split(',') if v else []
assert list(counts) == mods[1:]  # empty root module QS is checked in detail below
assert list(roots) == [n for n in ax if n.endswith('.proof')]
committed = Path('swarm/X230/evidence/verify.txt').read_text()
assert json.loads(committed.split('All raw PROOF names from axioms.out')[1]) == roots
assert len(roots) == len(list((p/'QS/Statements').glob('*.lean')))
assert all((p/'QS/Statements'/(n[3:-6]+'.lean')).is_file() for n in roots)
private = {n for n in ax if n.startswith('_private.')}
open_ax = {n for n in ax if 'sorryAx' in ax[n]}
dup = {n for n in ax if len(owners[n]) > 1}
print('AX rows, distinct, duplicated, sorryAx rows', counts.total(), len(ax), len(dup), sum(len(owners[n]) for n in open_ax))
print('private rows, distinct, with sorryAx', sum(len(owners[n]) for n in private), len(private), private & open_ax)
print('roots by (witness, open)', Counter(('witness' in n, bool(v)) for n,v in roots.items()))
print('links, distinct', sum(map(len,roots.values())), len(set().union(*roots.values())))
log = (s/'stock.log').read_text()
table = log.split('== status of the statements (X.proof)\n')[1].split('\n\n== result')[0]
fresh = Path('swarm/X230/review/check.txt').read_text()
assert fresh.strip().endswith('PASS') and fresh.split('== lean/check.sh')[1] == log.split('== lean/check.sh')[1]
for row, n in zip(table.splitlines(), sorted(roots), strict=True):
    name, state, result = row.split(maxsplit=2)
    # On this snapshot the only normalization needed is the final .proof.
    deps = sorted(x.removesuffix('.proof') for x in roots[n])
    assert (name, state, result) == (n, 'frozen', 'sorry: '+', '.join(deps) if deps else 'proved')
print('status block SHA256', sha256(table.encode()).hexdigest())

# The export contains exactly the edges retained by the cache-membership filter.
edges, deg, group = {}, {}, {}
seeds = set()
rev = defaultdict(list)
for line in (s/'profile.edges').open():
    m, n, d, hit, *tail = line.rstrip('\n').split('\t')
    assert m in owners[n] and n not in edges and hit in ('true','false')
    if hit == 'true':
        seeds.add(n)
    group[n] = m.split('.')[-1]
    deg[n] = int(d)
    edges[n] = list(filter(None,tail))
    assert len(edges[n]) == len(set(edges[n])) <= deg[n]
    for k in edges[n]:
        rev[k].append(n)
assert rev.keys() <= edges.keys()
print('nodes, retained edges, total direct refs', len(edges), sum(map(len, edges.values())), sum(deg.values()))
print('nodes private, repeated AX, private direct sorry', len(private & edges.keys()), len(dup & edges.keys()), len(private & seeds))


def visit(graph, todo, seen):
    while todo:
        n = todo.pop()
        if n not in seen:
            seen.add(n)
            yield n
            todo.extend(graph[n])


# Propagate sorry flags backwards independently of the status traversal.
affected = set(visit(rev, list(seeds), set()))
assert affected == open_ax & edges.keys()
print('direct sorry, affected nodes, AX sorry names outside graph', len(seeds), len(affected), sorted(open_ax - edges.keys()))
freq = Counter()
families = {f: {n for n in edges if group[n].startswith(f)} for f in ('TransverseInv','QuarticRigidity')}
for n, expected in roots.items():
    seen = set()
    assert [k for k in visit(edges,[n],seen) if k in seeds] == expected
    assert bool(expected) == (n in open_ax)
    overlap = [len(seen & nodes) for nodes in families.values()]
    if any(overlap):
        print(n, 'visited, new, transverse, quartic, refs', len(seen), len(seen-freq.keys()), *overlap, sum(deg[k] for k in seen))
    freq.update(seen)
assert freq.keys() == edges.keys()
print('ordered lists reproduced, visits, refs with repeats', len(roots), freq.total(), sum(freq[n]*deg[n] for n in edges))
for family,nodes in families.items():
    print(family, 'multiplicities', dict(Counter(freq[n] for n in nodes)))

# Strong components via two iterative traversals in opposite directions.
seen = set()
post = []
for n in edges:
    todo = [(n,False)]
    while todo:
        k, done = todo.pop()
        if done:
            post.append(k)
        elif k not in seen:
            seen.add(k)
            todo.append((k,True))
            todo.extend((v,False) for v in edges[k])
seen = set()
cycles = []
for n in reversed(post):
    if n not in seen:
        c = set(visit(rev,[n],seen))
        if len(c)>1 or n in edges[n]:
            cycles.append(c)
assert len(seen) == len(edges)
print('self edges, cyclic components by size, cyclic nodes with sorryAx',
      sum(n in d for n,d in edges.items()), dict(Counter(map(len,cycles))), len(set().union(*cycles) & affected))
if cycles:
    print('example', sorted(max(cycles,key=len))[:8])
cyclic = set().union(*cycles)
lost = [(n,k,sorted(ax[k]-ax[n])) for n,ns in edges.items() for k in ns if ax[k]-ax[n]]
print('retained edges with nonmonotone AX sets, parent names, parents in cycles',
      len(lost), len({n for n,_,_ in lost}), len({n for n,_,_ in lost} & cyclic))
print('missing axiom by edge',dict(Counter(a for _,_,diff in lost for a in diff)))
for row in sorted(lost)[:5]:
    print('example parent, child, missing',row)
