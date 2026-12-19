"""Import paths from a root module to a target, and a textual use check on each edge.

For each edge A -> B on a shortest import path, lists the declarations of B (theorem, lemma, def, abbrev,
structure, inductive, instance, opaque; with their namespace) whose name occurs in A's text. Textual, so it is
evidence of use only (`open` and dot notation can hide a use; a common short name can fake one). The decisive
check follows constants in proof terms (lean/check.py, getUsedConstantsAsSet). Also: which modules in the root's
closure import the target's cone directly (the frontier). Usage: paths.py ROOT TARGET [--all-frontier]
(after build_table.py, which writes scratch/M273/graph.json)."""
import collections, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
LP = os.path.join(ROOT, 'lean-pressure')
g = json.load(open(os.path.join(ROOT, 'scratch', 'M273', 'graph.json')))
deps = g['deps']
root, target = sys.argv[1], sys.argv[2]


def path_of(m):
    return os.path.join(LP, 'QS.lean' if m == 'QS' else m.replace('.', '/') + '.lean')


def src(m):
    return open(path_of(m), encoding='utf-8', errors='replace').read()


decl_re = re.compile(r'^\s*(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|public|nonrec|partial|unsafe)\s+)*'
                     r'(?:theorem|lemma|def|abbrev|structure|inductive|instance|opaque|class)\s+([^\s:({\[]+)', re.M)
ns_re = re.compile(r'^\s*(namespace|end)\s+([\w.]+)?', re.M)


def decls(m):
    out, stack = [], []
    for line in src(m).split('\n'):
        mm = ns_re.match(line)
        if mm and mm.group(1) == 'namespace':
            stack.append(mm.group(2))
            continue
        if mm and mm.group(1) == 'end' and stack and mm.group(2) and stack[-1].endswith(mm.group(2)):
            stack.pop()
            continue
        d = decl_re.match(line)
        if d:
            out.append('.'.join(stack + [d.group(1)]))
    return out


def used(a, b):
    ta = src(a)
    hits = []
    for full in decls(b):
        parts = full.split('.')
        for k in range(min(3, len(parts)), 0, -1):         # try the last 3, 2, 1 components
            name = '.'.join(parts[-k:])
            if len(name) >= 4 and re.search(r'(?<![\w.])' + re.escape(name) + r'(?![\w])', ta):
                hits.append(full)
                break
    return hits


# shortest paths by BFS from root over imports
prev = {root: None}
q = collections.deque([root])
while q:
    x = q.popleft()
    for d in deps[x]:
        if d not in prev:
            prev[d] = x
            q.append(d)
if target not in prev:
    sys.exit('%s does not import %s' % (root, target))
p, x = [], target
while x:
    p.append(x)
    x = prev[x]
p.reverse()
print('shortest import path (%d edges):' % (len(p) - 1))
for a, b in zip(p, p[1:]):
    h = used(a, b)
    print('  %s -> %s : %d of %d declarations of the target named in the importer %s' %
          (a, b, len(h), len(decls(b)), h[:6]))

# frontier: modules in the root's closure, outside the target's cone, that import a module of the cone
def closure(r):
    s, st = set(), [r]
    while st:
        y = st.pop()
        if y not in s:
            s.add(y)
            st.extend(deps[y])
    return s


rc = closure(root)
# the cone: modules in rc that (transitively) import the target
cone = {m for m in rc if target in closure(m)}
print('\nmodules in the closure of %s that import %s transitively: %d' % (root, target, len(cone)))
print('of which in QS.Proofs/Lib/Data:', collections.Counter(m.split('.')[1] for m in cone))
if '--all-frontier' in sys.argv:
    for m in sorted(cone):
        print('   ', m)
