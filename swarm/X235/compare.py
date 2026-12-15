"""Validate and compare all 88 checked closures, after both Lean commands exit."""
from collections import Counter
import json
import sys

from graph import Graph, MODES, Solution, require
from run import ALLOWED, CHECK, RING, SCRATCH, digest, inputs, stock


def write(name, data):
    (SCRATCH / name).write_text(json.dumps(data, sort_keys=True, indent=2) + '\n')


def baseline(modules, proofs, g):
    for path, expected in [('modules', modules), ('roots', proofs + [RING, RING + '.mk'])]:
        require((SCRATCH / path).read_text().splitlines() == expected, path)
    stock_src = (CHECK / 'Axioms.lean').read_text()
    header = ''.join(f'import {n}\n' for n in modules)
    require(stock_src.startswith(header + '\nopen Lean') and
            stock_src.count('"' + r'\n'.join(modules[1:]) + '"') == 1, 'stock module order')
    require({m for m in g.modules if m == 'QS' or m.startswith('QS.')} == set(modules[1:]),
            'unexpected QS imports')
    ax, proof = stock(CHECK / 'axioms.out')
    require(set(proofs) == set(proof), 'unexpected stock proof list')
    require(sorted(p[1] for p in g.proofs) == sorted(proofs), 'wrong .proof inventory')
    for module, n, parts, exact in g.proofs:
        require(exact == 'true' and parts == tuple(n.split('.')), f'proof type/name {n}')
        v, stmt = g.lookup(n), g.lookup(n.removesuffix('.proof'))
        require(v not in g.alts and stmt not in g.alts and len(ax[n]) == 1 and
                g.entries[v].module == module == ax[n][0][0] and module.startswith('QS.Proofs.')
                and g.entries[stmt].kind == 'def' and
                g.entries[stmt].module == 'QS.Statements.' + parts[1], f'ambiguous root {n}')
    log = (SCRATCH / 'check.log').read_text()
    require(log.strip().endswith('PASS'), 'ordinary check incomplete or failed')
    table = log.split('== status of the statements (X.proof)\n')[1].split('\n\n== result')[0]
    for row, name in zip(table.splitlines(), sorted(proof), strict=True):
        n, state, verdict = row.split(maxsplit=2)
        require(n == name and state == 'frozen' and
                ((verdict == 'proved' and not proof[n]) or
                 (verdict.startswith('sorry: ') and proof[n])), f'display mismatch {name}')
    print('ordinary AX rows', sum(map(len, ax.values())), 'PROOF rows', len(proof),
          'sha256', digest(CHECK / 'axioms.out'))
    return ax, proof


def ordinary_differences(s, ax):
    g = s.g
    reached, diff = 0, []
    for v in s.union(len(g.roots)):
        n = g.names[v]
        mods = [row.module for row in [g.entries[v], *g.alts.get(v, ())]
                if row.module.startswith('QS.')]
        if not mods:
            continue
        reached += 1
        require(sorted(m for m, a in ax[n]) == sorted(mods), f'AX occurrences {n}')
        fresh = set(s.names(s.sets(v)[0]))
        for m, a in ax[n]:
            if a != fresh:
                diff.append(dict(name=n, module=m, stock=sorted(a), fresh=sorted(fresh)))
                if 'sorryAx' in fresh - a:
                    print('MISSING AX FLAG', s.path(v, g.lookup('sorryAx')), flush=True)
    print('reachable project names', reached, 'different AX rows', len(diff))
    write('differences.json', diff)


def check(s, mode, proofs, ax, proof):
    g = s.g
    for idx in s.axiom_ids:
        n = g.names[idx]
        if n not in ALLOWED | {'sorryAx'} or idx != g.lookup(n):
            root = next(r for r in g.roots if idx in s.sets(r)[0])
            print('FORBIDDEN AXIOM', mode, s.path(root, idx), flush=True)
            raise ValueError('forbidden axiom')
    for n in proofs:
        v = g.lookup(n)
        axs, opened = s.sets(v)
        fresh, links = set(s.names(axs)), s.names(opened)
        if not proof[n] and 'sorryAx' in fresh:
            print('FALSE PROVED', mode, s.path(v, g.lookup('sorryAx')), flush=True)
        require(('sorryAx' in fresh) == bool(links) and ax[n][0][1] == fresh and
                sorted(proof[n]) == links, f'{mode}: {n} {fresh} {links} vs {ax[n]}, {proof[n]}')


def root_evidence(s, targets):
    records = {}
    for i, (name, v) in enumerate(zip(targets, s.g.roots, strict=True)):
        count, sha = s.walk(i)
        axs, opened = s.sets(v)
        records[name] = dict(count=count, sha256=sha, axioms=s.names(axs),
                             direct_placeholders=s.names(opened))
        if name == 'QS.PressureRigidity.proof':
            write('pressure-paths.json', {s.g.names[w]: s.path(v, w) + ' -> sorryAx' for w in opened})
    write('roots.json', records)
    return records


def main():
    modules, targets = inputs()
    proofs = targets[:-2]
    path = SCRATCH / 'graph.tsv'
    print('graph sha256', digest(path), flush=True)
    g = Graph(path, targets)
    print('modules', len(g.modules), 'occurrences', g.occurrences,
          'distinct, duplicated', g.inventory, 'exported', len(g.entries),
          'unsafe/partial', g.safety[:5], flush=True)
    require(not g.safety, 'review unsafe or partial entries')
    # The graph uses structural IDs. Reject ambiguous presentation in this comparison.
    require(len(g.names) == len(set(g.names)), 'review noninjective name displays')
    ax, proof = baseline(modules, proofs, g)
    metrics, roots = {}, {}
    for mode in MODES:
        s = Solution(g, mode)
        check(s, mode, proofs, ax, proof)
        metrics[mode] = info = s.describe(len(proofs))
        print(mode, {k: v for k, v in info.items() if k != 'open'}, flush=True)
        if mode == 'lean':
            ordinary_differences(s, ax)
            roots = root_evidence(s, targets)
            for n in targets[-2:]:
                r = roots[n]
                print(n, 'stock', sorted(ax[n][0][1]), 'fresh', r['axioms'], r['count'])
                require(set(r['axioms']) == ALLOWED and
                        ax[n][0][1] == (set() if n == RING else ALLOWED), 'Ring control')
            require(roots[RING]['sha256'] == roots[RING + '.mk']['sha256'], 'Ring SCC')
            opens = set(s.open_ids)
            for v in opens:
                ty, value, _, _ = g.entries[v].batches
                require(g.lookup('sorryAx') in value and g.lookup('sorryAx') not in ty
                        and g.entries[v].kind == 'thm'
                        and g.entries[v].module.startswith(('QS.Proofs.', 'QS.Lib.')),
                        f'unusual direct placeholder {g.names[v]}')
            write('placeholders.json', {g.names[v]: g.entries[v].module for v in opens})
            print('direct placeholders', len(opens),
                  'links', sum(len(x['direct_placeholders']) for x in roots.values()))
            print('status (witness, open)', Counter(('_witness' in n, bool(proof[n])) for n in proofs))
        else:
            for n in targets:
                a, b = map(s.names, s.sets(g.lookup(n)))
                require(roots[n]['axioms'] == a and roots[n]['direct_placeholders'] == b,
                        f'{mode}: changed summary at {n}')
        del s
    write('metrics.json', metrics)
    reps = {}
    for v, alts in g.alts.items():
        selected = g.entries[v]
        reps[g.names[v]] = dict(selected=selected.module,
                                others=[[r.module, r.tag, r.batches == selected.batches] for r in alts])
    write('duplicates.json', reps)
    print('duplicate names', len(reps), 'alternative occurrences (tag, identical batches)',
          Counter((r.tag, r.batches == g.entries[v].batches) for v in g.alts for r in g.alts[v]))
    print('verified all roots')


if __name__ == '__main__':
    try:
        main()
    except MemoryError:
        print('unfinished, memory cap', file=sys.stderr)
        sys.exit(3)
