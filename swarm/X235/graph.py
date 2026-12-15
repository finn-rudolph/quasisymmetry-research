"""Read Export.lean's graph and solve reachability without imported summaries."""
from collections import Counter, defaultdict, deque
from dataclasses import dataclass
import hashlib
import json


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def ids(text):
    return tuple(map(int, text.split(','))) if text else ()


def label(raw):
    name, *parts = json.loads(raw)
    return name, tuple(parts)


@dataclass(slots=True)
class Entry:
    module: str
    kind: str
    batches: tuple
    tag: str


# The three additions to the base relation are cumulative.
MODES = ('lean', 'expanded', 'groups', 'occurrences')


class Graph:
    def __init__(self, path, targets):
        self.modules, self.proofs, self.names, self.entries = [], [], [], []
        self.alts = defaultdict(list)
        self.index = {}
        self.private = set()
        self.safety = []
        self.roots = None
        self.inventory = None
        self.occurrences = 0
        self.display = {}
        end = None
        with open(path) as f:
            for raw in f:
                require(end is None and raw.endswith('\n'), 'trailing or incomplete line')
                tag, *cols = raw[:-1].split('\t')
                if tag == 'M':
                    i, n, size = cols
                    require(int(i) == len(self.modules), 'module number')
                    self.modules.append(label(n)[0])
                    self.occurrences += int(size)
                elif tag == 'P':
                    i, n, match = cols
                    self.proofs.append((self.modules[int(i)], *label(n), match))
                elif tag == 'I':
                    require(self.inventory is None and len(cols) == 2, 'bad inventory')
                    self.inventory = tuple(map(int, cols))
                elif tag == 'R':
                    require(self.roots is None and len(cols) == 1, 'bad root list')
                    self.roots = ids(cols[0])
                elif tag in ('D', 'V', 'S'):
                    i, m, raw_name, kind, unsafe, partial, ty, value, extra, group = cols
                    i = int(i)
                    require(i == len(self.names), f'out of sequence at {i}')
                    name, parts = label(raw_name)
                    row = Entry(self.modules[int(m)], kind,
                                (ids(ty), ids(value), ids(extra), ids(group)), tag)
                    if (unsafe, partial) != ('false', 'false'):
                        self.safety.append((name, unsafe, partial))
                    if tag != 'D':
                        require(kind == 'thm', 'unexpected alternative')
                        self.alts[i].append(row)
                        self.display[i] = raw_name
                        continue
                    require(self.display.get(i, raw_name) == raw_name, 'alternative name')
                    require(parts not in self.index, f'duplicate ID for {name}')
                    self.names.append(name)
                    self.index[parts] = i
                    if parts[0] == '_private':
                        self.private.add(i)
                    self.entries.append(row)
                elif tag == 'END':
                    end, = map(int, cols)
                else:
                    raise ValueError(f'unknown tag {tag}')
        require(end == len(self.names) and end and self.inventory and self.roots,
                'incomplete graph')
        for v, alts in self.alts.items():
            require(v < end and self.entries[v].kind == 'thm', 'missing selected body')
            for alt in alts:
                if alt.tag == 'S':
                    require(alt.batches == self.entries[v].batches, 'unequal same-body edges')
        for row in self.entries:
            require(row.kind in {'ax', 'def', 'thm', 'opaque', 'quot', 'ind', 'ctor', 'rec'},
                    'unknown declaration kind')
        require(len(self.modules) == len(set(self.modules)), 'ambiguous module label')
        require(tuple(self.lookup(n) for n in targets) == self.roots, 'root mismatch')

    def lookup(self, name):
        """Only for simple external inputs, never strip private or numeric parts."""
        return self.index[tuple(name.split('.'))]

    def edges(self, mode):
        width = (2, 3, 4, 4)[MODES.index(mode)]
        adj = []
        for i, row in enumerate(self.entries):
            vs = [v for batch in row.batches[:width] for v in batch]
            if mode == 'occurrences':
                for alt in self.alts.get(i, ()):
                    vs.extend(v for batch in alt.batches for v in batch)
            adj.append(tuple(dict.fromkeys(vs)))
        n = len(adj)
        for i, vs in enumerate(adj):
            if vs and (min(vs) < 0 or max(vs) >= n):
                raise ValueError(f'unresolved edge from {self.names[i]}')
        return adj


def components(adj):
    """Iterative Tarjan. Each component has edges only to itself and earlier components."""
    n = len(adj)
    order, low, comp = [-1] * n, [0] * n, [-1] * n
    active, groups = [], []
    clock = 0
    for v in range(n):
        if order[v] != -1:
            continue
        todo = [(v, iter(adj[v]))]
        active.append(v)
        low[v] = order[v] = clock
        clock += 1
        while todo:
            v, it = todo[-1]
            w = next(it, None)
            if w is None:
                todo.pop()
                if low[v] == order[v]:
                    group = []
                    while True:
                        w = active.pop()
                        comp[w] = len(groups)
                        group.append(w)
                        if w == v:
                            break
                    groups.append(group)
                if todo:
                    parent = todo[-1][0]
                    low[parent] = min(low[parent], low[v])
            elif order[w] == -1:
                todo.append((w, iter(adj[w])))
                active.append(w)
                low[w] = order[w] = clock
                clock += 1
            elif comp[w] == -1:
                low[v] = min(low[v], order[w])
    return comp, groups


def bit_indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


class Solution:
    def __init__(self, graph, mode):
        self.g = graph
        self.adj = graph.edges(mode)
        comp, groups = components(self.adj)
        self.comp, self.groups = comp, groups
        self.axiom_ids = [i for i, e in enumerate(graph.entries) if e.kind == 'ax']
        sorry = graph.index.get(('sorryAx',))
        self.open_ids = [i for i, edges in enumerate(self.adj)
                         if sorry is not None and sorry in edges]
        self.ax = [0] * len(groups)
        self.open = [0] * len(groups)
        self.reach = [0] * len(groups)
        for source, masks in [(self.axiom_ids, self.ax), (self.open_ids, self.open),
                              (graph.roots, self.reach)]:
            for bit, v in enumerate(source):
                masks[comp[v]] |= 1 << bit
        for j, group in enumerate(groups):
            for v in group:
                for w in self.adj[v]:
                    k = comp[w]
                    if k > j:
                        raise ValueError('bad component order')
                    self.ax[j] |= self.ax[k]
                    self.open[j] |= self.open[k]
        for j in reversed(range(len(groups))):
            for v in groups[j]:
                for w in self.adj[v]:
                    self.reach[comp[w]] |= self.reach[j]
        if mode == 'occurrences':
            require(all(self.reach), 'unreachable records in full graph')

    def sets(self, v):
        j = self.comp[v]
        return (frozenset(self.axiom_ids[b] for b in bit_indices(self.ax[j])),
                frozenset(self.open_ids[b] for b in bit_indices(self.open[j])))

    def names(self, group):
        return sorted(self.g.names[i] for i in group)

    def union(self, nroots):
        mask = (1 << nroots) - 1
        return [v for v, j in enumerate(self.comp) if self.reach[j] & mask]

    def describe(self, nroots):
        nodes = self.union(nroots)
        active = {self.comp[v] for v in nodes}
        multi = [len(self.groups[i]) for i in active if len(self.groups[i]) > 1]
        entries = self.g.entries
        return dict(nodes=len(nodes), edges=sum(len(self.adj[v]) for v in nodes),
                    kinds=dict(Counter(entries[v].kind for v in nodes)),
                    modules=len({entries[v].module for v in nodes}),
                    private=sum(v in self.g.private for v in nodes),
                    repeated=sum(v in self.g.alts for v in nodes),
                    self_edges=sum(v in self.adj[v] for v in nodes),
                    cyclic_components=len(multi), largest=max(multi, default=1),
                    cyclic_nodes=sum(multi),
                    mutual_ind=sum(entries[v].kind == 'ind' and len(entries[v].batches[2]) > 1
                                   for v in nodes),
                    source_groups=sum(bool(entries[v].batches[3]) for v in nodes),
                    axioms=self.names(set(nodes).intersection(self.axiom_ids)),
                    open=self.names(set(nodes).intersection(self.open_ids)))

    def walk(self, root):
        """Independent root-local DFS for comparison with both propagation passes."""
        v = self.g.roots[root]
        seen = bytearray(len(self.adj))
        stack = [v]
        seen[v] = 1
        while stack:
            for w in self.adj[stack.pop()]:
                if not seen[w]:
                    seen[w] = 1
                    stack.append(w)
        flag = 1 << root
        require(all(bool(seen[u]) == bool(self.reach[j] & flag)
                    for u, j in enumerate(self.comp)), f'closure disagreement at {v}')
        require(self.sets(v) == (frozenset(w for w in self.axiom_ids if seen[w]),
                                 frozenset(w for w in self.open_ids if seen[w])),
                f'axiom disagreement at {v}')
        return sum(seen), hashlib.sha256(seen).hexdigest()

    def path(self, v, target):
        """Shortest edge witness for diagnostics, including a path through a cycle."""
        parent = {v: None}
        todo = deque([v])
        while todo and target not in parent:
            u = todo.popleft()
            for w in self.adj[u]:
                if w not in parent:
                    parent[w] = u
                    todo.append(w)
        chain = []
        while target is not None:
            chain.append(self.g.names[target])
            target = parent[target]
        return ' -> '.join(reversed(chain))
