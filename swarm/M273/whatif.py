"""Critical path of a cold build from recorded module times, as the imports stand and after a definition/proof
split of 13's corrected-row chain (a what-if on the import graph; no Lean is changed).

The chain: TransverseInvRaw{Tangent,Normal,Area,R43}, TransverseInvN (theorems val_*, identity_N with the
definitions Jet.v*, Jet.co*, Jet.N in the same files) and TransverseInvCorrect (structure Correct with the
theorem Flow.correct). The split moves every definition and the structure into a definitions module DEFS
(cost 0 here) that imports what the chain imports outside itself. A module keeps an import of the chain's proofs
only if its text names a chain theorem (val_W/N/L/R.., identity_N) or Flow.correct / Germ.correct / x.correct
(text evidence; lean/check.py's constant traversal would decide). Everything else imports DEFS instead.
Costs: the largest recorded time per module (scratch/M273/coverage_plus.json; unrecorded modules 0 s), or
measured elapsed with --measured (build_table's modules.tsv). Usage: whatif.py [--measured]
"""
import functools, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
LP = os.path.join(ROOT, 'lean-pressure')
g = json.load(open(os.path.join(ROOT, 'scratch', 'M273', 'graph.json')))
deps = {m: list(d) for m, d in g['deps'].items()}
if '--measured' in sys.argv:
    cost = {}
    for line in open(os.path.join(ROOT, 'swarm', 'M273', 'modules.tsv')):
        if line.startswith('#') or line.startswith('module\t'):
            continue
        w = line.rstrip('\n').split('\t')
        hdr = None
    import csv
    rows = list(csv.DictReader((l for l in open(os.path.join(ROOT, 'swarm', 'M273', 'modules.tsv'))
                                if not l.startswith('#')), delimiter='\t'))
    for r in rows:
        # measured elapsed where complete; timeout / OOM rows are lower bounds: take the larger record then
        if r.get('meas_status') == 'ok' and r['elapsed_s']:
            cost[r['module']] = float(r['elapsed_s'])
        else:
            cost[r['module']] = max(float(r['elapsed_s'] or 0), float(r['rec_max_s'] or 0))
else:
    cost = json.load(open(os.path.join(ROOT, 'scratch', 'M273', 'coverage_plus.json')))['best']

CHAIN = ['QS.Data.TransverseInvRawTangent', 'QS.Data.TransverseInvRawNormal', 'QS.Data.TransverseInvRawArea',
         'QS.Data.TransverseInvRawR43', 'QS.Data.TransverseInvN']
CORRECT = 'QS.Proofs.TransverseInvCorrect'
thm_re = re.compile(r'(?<![\w])(val_(?:W40|W31|W22|W13|W04|N31|N22|N13|N04|L22|L13|L04|R43)|identity_N)(?![\w])')
call_re = re.compile(r'(Flow\.correct|Germ\.correct|\.correct)(?![\w])')


def text(m):
    return open(os.path.join(LP, m.replace('.', '/') + '.lean'), encoding='utf-8', errors='replace').read()


def longest(dep, c):
    sys.setrecursionlimit(100000)

    @functools.lru_cache(None)
    def fin(m):
        pre = max((fin(x) for x in dep[m]), default=(0.0, ()))
        return (pre[0] + c.get(m, 0.0), pre[1] + ((m,) if c.get(m, 0) > 0 else ()))
    end = max(dep, key=lambda m: fin(m)[0])
    return fin(end), end


(t0, ch0), e0 = longest(deps, cost)
print('as the imports stand: %.0f s (%.1f h), ending at %s' % (t0, t0 / 3600, e0))
for m in ch0:
    print('   %8.0f s  %s' % (cost[m], m))

def closure(dep, r):
    s, st = set(), [r]
    while st:
        x = st.pop()
        if x not in s:
            s.add(x)
            st.extend(dep[x])
    return s


proof_users, callers = set(), set()
for m in deps:
    if m in CHAIN or m == CORRECT or m == 'QS':
        continue
    t = text(m)
    if thm_re.search(t):
        proof_users.add(m)
    if call_re.search(t) and CORRECT in closure(deps, m):
        callers.add(m)
print('\nmodules outside the chain naming a chain theorem:', sorted(proof_users))
print('modules calling .correct (Flow.correct, Germ.correct, x.correct):', sorted(callers))

new = {}
outside = set()
for m in CHAIN + [CORRECT]:
    outside |= {d for d in deps[m] if d not in CHAIN and d != CORRECT}
new['DEFS'] = sorted(outside)
for m, ds in deps.items():
    if m in CHAIN or m == CORRECT:
        new[m] = list(ds)
        continue
    nd = [d for d in ds if d not in CHAIN and d != CORRECT]
    if len(nd) < len(ds):
        nd.append('DEFS')
    if m in proof_users or m in callers:
        nd.append(CORRECT)
    new[m] = nd
(t1, ch1), e1 = longest(new, cost)
print('\nafter the definition/proof split: %.0f s (%.1f h), ending at %s' % (t1, t1 / 3600, e1))
for m in ch1:
    print('   %8.0f s  %s' % (cost[m], m))


print('\ncompanion proofs whose closure still contains the chain proofs after the split:')
for n in ['TransverseKernelRigidity', 'ParticularAlgebraicity', 'ParticularConics', 'QuarticRigidity',
          'CubicFirstExclusion', 'PressureP6Rigidity', 'RankOneCircle', 'DefiniteCircle']:
    print('   %-26s before %-5s after %s' % (n, 'QS.Data.TransverseInvRawNormal' in closure(deps, 'QS.Proofs.' + n),
                                         'QS.Data.TransverseInvRawNormal' in closure(new, 'QS.Proofs.' + n)))


def chain_to(dep, c, root):
    sys.setrecursionlimit(100000)
    memo = {}

    def fin(m):
        if m not in memo:
            pre = max((fin(x) for x in dep[m]), default=(0.0, ()))
            memo[m] = (pre[0] + c.get(m, 0.0), pre[1] + ((m,) if c.get(m, 0) > 0 else ()))
        return memo[m]
    return fin(root)


print('\nlongest recorded chain into each costly companion proof (before -> after the split):')
for n in ['TransverseKernelRigidity', 'ParticularAlgebraicity', 'ParticularPlaces', 'ParticularConics',
          'QuarticRigidity', 'ClockCurveExclusion', 'CubicFirstExclusion', 'IndependentClockDimension',
          'IndependentClockExclusion', 'PressureP6Rigidity', 'DefiniteCircle', 'RankOneCircle', 'AngularRigidity',
          'PressureRigidity', 'ParticularAlgebraicity_witness', 'CubicFirstExclusion_witness']:
    r = 'QS.Proofs.' + n
    b, a2 = chain_to(deps, cost, r), chain_to(new, cost, r)
    print('  %-32s %7.0f s -> %7.0f s   %s' % (n, b[0], a2[0], ' > '.join(x.split('.')[-1] for x in a2[1] if cost.get(x, 0) >= 500)))
