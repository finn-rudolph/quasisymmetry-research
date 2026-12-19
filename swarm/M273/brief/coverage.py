"""First test for M273: how much of the current pressure build has a measured time in the committed logs?

Reads lean-pressure/QS (import graph at the checkout), the stripped cluster logs of the pressure work
(rounds/R24/cluster_out, rounds/pressure-verification/cluster_out) and the job registers (JOBS.md), and reports
coverage of per-module timings, overall and per companion proof closure.
Usage: python swarm/M273/brief/coverage.py [--top N]
"""
import os, re, sys, glob, collections, json

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
LP = os.path.join(ROOT, 'lean-pressure')
top = int(sys.argv[sys.argv.index('--top') + 1]) if '--top' in sys.argv else 40

# 1. modules and imports
mods = {}
for dp, _, fs in os.walk(os.path.join(LP, 'QS')):
    for f in fs:
        if f.endswith('.lean'):
            p = os.path.join(dp, f)
            m = os.path.relpath(p, LP)[:-5].replace('/', '.')
            mods[m] = p
imp_re = re.compile(r'^\s*(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?([\w.]+)', re.M)
deps = {}
size = {}
for m, p in mods.items():
    src = open(p, encoding='utf-8', errors='replace').read()
    size[m] = len(src)
    deps[m] = sorted({d for d in imp_re.findall(src) if d in mods})

def closure(roots):
    seen, st = set(), list(roots)
    while st:
        x = st.pop()
        if x in seen:
            continue
        seen.add(x)
        st.extend(deps[x])
    return seen

# 2. timings from logs: (module) -> list of (seconds, file)
t_re = re.compile(r'(?:Built|Compiled|Replayed) (QS\.[\w.]+) \((\d+(?:\.\d+)?)(ms|s)\)')
times = collections.defaultdict(list)
files = []
for base in ['rounds/R24/cluster_out', 'rounds/pressure-verification/cluster_out']:
    for p in glob.glob(os.path.join(ROOT, base, '**', '*'), recursive=True):
        if os.path.isfile(p) and 'ORCH_comparator' not in p:
            files.append(p)
for p in files:
    try:
        txt = open(p, encoding='utf-8', errors='replace').read()
    except Exception:
        continue
    for m, v, u in t_re.findall(txt):
        s = float(v) / (1000 if u == 'ms' else 1)
        times[m].append((s, os.path.relpath(p, ROOT)))

# 3. free-text times in the job registers: "<LastComponent> <N> s" or "<LastComponent> (<N> s"
last = collections.defaultdict(list)
for m in mods:
    last[m.split('.')[-1]].append(m)
reg_times = collections.defaultdict(list)
for jp in ['rounds/R24/JOBS.md', 'rounds/pressure-verification/JOBS.md', 'rounds/R24/formalization/check_times.md']:
    txt = open(os.path.join(ROOT, jp), encoding='utf-8').read()
    for name, v in re.findall(r'\b([A-Z][A-Za-z0-9]+)\W{0,3}(?:took\s+)?(\d[\d,]*(?:\.\d+)?)\s?s\b', txt):
        if name in last and len(last[name]) == 1:
            reg_times[last[name][0]].append((float(v.replace(',', '')), jp))

current = set(mods)
timed = {m for m in times if m in current}
reg_only = {m for m in reg_times if m not in timed}
stale = {m for m in times if m not in current}
print('current modules', len(current), 'by dir', collections.Counter(m.split('.')[1] for m in current))
print('modules with a Lake time in a committed log:', len(timed), '; only a time in a register text:', len(reg_only),
      '; logged modules no longer in the tree:', len(stale))
best = {}
for m in current:
    vals = [s for s, _ in times.get(m, [])] + [s for s, _ in reg_times.get(m, [])]
    if vals:
        best[m] = max(vals)
print('sum of max known times over current modules: %.0f s (%.1f h)' % (sum(best.values()), sum(best.values()) / 3600))
big = sorted(best.items(), key=lambda kv: -kv[1])
print('\nTop modules by largest recorded time:')
for m, s in big[:top]:
    srcs = sorted({f for _, f in times.get(m, []) + reg_times.get(m, [])})
    print('  %8.0f s  %-55s %6.1f MB  %s' % (s, m, size[m] / 1e6, srcs[0] if srcs else ''))
# size coverage: data modules by size, timed or not
print('\nLargest source files (MB) and whether they have a time:')
for m in sorted(current, key=lambda x: -size[x])[:top]:
    print('  %6.1f MB  %-55s %s' % (size[m] / 1e6, m, ('%.0f s' % best[m]) if m in best else 'NO TIME'))

# 4. per companion
names = sorted(os.path.basename(p)[:-5] for p in glob.glob(os.path.join(LP, 'QS/Statements/*.lean')))
comp = [n for n in names if '_witness' not in n]
cl = {n: closure(['QS.Proofs.' + n]) for n in comp}
users = collections.Counter()
for n in comp:
    for m in cl[n]:
        users[m] += 1
print('\nPer companion: closure size, MB of source, timed modules in closure, known seconds (sum of max), '
      'own modules (used by no other companion... closure-exclusive), own known seconds')
rows = []
for n in comp:
    c = cl[n]
    own = {m for m in c if users[m] == 1}
    rows.append((n, len(c), sum(size[m] for m in c) / 1e6, sum(1 for m in c if m in best),
                 sum(best.get(m, 0) for m in c), len(own), sum(best.get(m, 0) for m in own),
                 sum(size[m] for m in own) / 1e6))
for r in sorted(rows, key=lambda r: -r[4]):
    print('  %-28s closure %5d  %7.1f MB  timed %4d  known %8.0f s | own %4d  %8.0f s  %6.1f MB' % r)
reach = closure(['QS.Proofs.PressureRigidity'])
print('\nmodules reachable from QS.Proofs.PressureRigidity:', len(reach), 'of', len(current),
      '; source MB', round(sum(size[m] for m in reach) / 1e6, 1), 'of', round(sum(size.values()) / 1e6, 1))
unreach = [m for m in current if m not in reach and not m.startswith('QS.Tests') and '_witness' not in m]
print('non-test, non-witness modules not reachable from the top proof:', len(unreach),
      '; known seconds in them: %.0f' % sum(best.get(m, 0) for m in unreach))
os.makedirs(os.path.join(ROOT, 'scratch', 'M273'), exist_ok=True)
json.dump({'best': best, 'deps': deps, 'size': size}, open(os.path.join(ROOT, 'scratch', 'M273', 'coverage.json'), 'w'))

# 5. home companions: for each module, the companions whose proof closure contains it and that do not contain
#    another such companion's proof module (the lowest companions in the dependency order that use it)
print('\nHome attribution (each module to the lowest companions whose proof imports it; shared modules split):')
home = collections.defaultdict(float)
home_mb = collections.defaultdict(float)
home_n = collections.Counter()
home_untimed_mb = collections.defaultdict(float)
for m in reach:
    cs = [n for n in comp if m in cl[n]]
    mins = [n for n in cs if not any(o != n and ('QS.Proofs.' + o) in cl[n] for o in cs)]
    for n in mins:
        home[n] += best.get(m, 0) / len(mins)
        home_mb[n] += size[m] / 1e6 / len(mins)
        home_n[n] += 1 / len(mins)
        if m not in best:
            home_untimed_mb[n] += size[m] / 1e6 / len(mins)
for n in sorted(comp, key=lambda n: -home[n]):
    if home_n[n]:
        print('  %-28s modules %6.0f  source %6.1f MB (untimed %6.1f MB)  known %8.0f s' %
              (n, home_n[n], home_mb[n], home_untimed_mb[n], home[n]))
wit = [n for n in names if '_witness' in n]
wcl = closure(['QS.Proofs.' + n for n in wit])
extra = [m for m in wcl if m not in reach]
print('\nwitness closures add', len(extra), 'modules beyond the top proof, source %.1f MB, known %.0f s' %
      (sum(size[m] for m in extra) / 1e6, sum(best.get(m, 0) for m in extra)))
allp = closure(['QS.Proofs.' + n for n in names])
dead = [m for m in current if m not in allp and not m.startswith('QS.Tests')]
print('modules used by no proof or witness proof (Tests excluded):', len(dead), 'source %.1f MB' %
      (sum(size[m] for m in dead) / 1e6))
