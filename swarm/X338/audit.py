"""Static checks, project import counts and rebuild sets.

Run in this checkout after the Jacobian commit, from the repository root.
    swarm/sw run X338 swarm/X338/audit.py > swarm/X338/audit.txt
Also writes the module list in swarm/X338/rebuild.txt.
"""
from collections import Counter
from graphlib import TopologicalSorter
from pathlib import Path
import re
import subprocess
import sys

project = Path('lean-pressure')
sys.path.insert(0, str(project))
import check

base = '431c975d402e29b95570ac6886145350c9984c56'
cut = {'QS.Lib.PressureInputShape'}
cut.update('QS.Data.PressureInputRow3Data' + end for end in ('', 'W', 'X'))
cut.update('QS.Data.PressureQuarticData' + end for end in ('A', 'B', 'E', 'S', 'Wv'))


def git(*args):
    return subprocess.check_output(['git', *args], text=True)


def names(mods):
    return ', '.join(f'{v} {k}' for k, v in sorted(Counter(m.split('.')[1] for m in mods).items()))


def audit():
    assert __debug__
    files = check.project_files(project)
    modules = {check.module_of(f) for f in files if f != 'QS.lean'}
    tracked = git('ls-tree', '-r', '--name-only', base + ':lean-pressure/QS').splitlines()
    original = {check.module_of('QS/' + f) for f in tracked if f.endswith('.lean')}
    print('Base', base, len(original), 'QS.* modules')
    print('Removed', len(original - modules), names(original - modules))
    print('Added', sorted(modules - original))
    print('Current', len(modules), names(modules))

    # check.py step 1 with additional checks on draft rows and embedded digests.
    rows, errors = check.read_register(project)
    assert not errors, errors
    reg = {f for f in files if check.dir_class(f) in check.REGISTERED}
    assert reg == rows.keys(), reg ^ rows.keys()
    for f, row in rows.items():
        assert check.sha256(project / f) == row['sha'], f
        if check.dir_class(f) == 'Data':
            with (project / f).open() as fp:
                header = fp.read(5000)
            for src, sha in re.findall(r'^(\S+\.\w+) ([a-f0-9]{64})', header, re.M):
                assert check.sha256(src) == sha, (f, src)
    print('Register', len(rows), 'rows', Counter(r['state'] for r in rows.values()), 'all digests match')
    changed = {check.module_of(f.removeprefix('lean-pressure/')) for f in git(
        'diff', '--no-renames', '--name-only', '--diff-filter=AM', base, '--', 'lean-pressure/QS'
    ).splitlines() if f.endswith('.lean')}
    assert changed <= modules
    assert all(check.file_of(m) not in rows or rows[check.file_of(m)]['state'] == 'draft' for m in changed)
    assert not any(m.startswith('QS.Defs.') for m in original - modules)
    removed = {m.removeprefix('QS.Statements.') for m in original - modules if '.Statements.' in m}
    expected = {'PressureRigidity', 'ParticularAlgebraicity_witness',
                'ParticularPlaces_witness', 'ParticularConics_witness'}
    for n in ('QuarticRigidity', 'ClockCurveExclusion', 'CubicFirstExclusion',
              'PressureP6Rigidity', 'ForceFreeProfile'):
        expected.update([n, n+'_witness'])
    assert removed == expected, removed ^ expected
    for m in removed:
        assert 'QS.Proofs.' + m in original - modules
    print('Only the authorized statements and witnesses left. No surviving frozen source edited.')

    # Full import parse, including the project header and all private and meta edges.
    graph, math = {}, set()
    extras = [str(p.relative_to(project)) for p in project.glob('cert/*/*.lean')]
    extras.append('gen/rowlift_parts.lean')
    for f in files + extras:
        deps = {m for _, m in check.imports_of(check.strip_lean((project / f).read_text()))}
        math.update(m for m in deps if m.startswith('Mathlib.'))
        qs = deps - math
        assert qs <= modules | {'QS'}, (f, qs - modules)
        if f.startswith('QS'):
            graph[check.module_of(f)] = qs
    for m in math:
        assert (project / '.lake/packages/mathlib' / check.file_of(m)).exists(), m
    assert len(list(TopologicalSorter(graph).static_order())) == len(files)
    # This one measurement, outside the package, explicitly runs against ac420cd.
    archived = project / 'gen/rowlift_parts_ac420cd.lean'
    for _, m in check.imports_of(check.strip_lean(archived.read_text())):
        git('cat-file', '-e', 'ac420cd:lean-pressure/' + check.file_of(m))
    print('All package, cert/ and measurement imports resolve at their target revisions,',
          len(math), 'external modules. No cycles.')
    tests = {m for m in modules if m.startswith('QS.Tests.')}
    proofs = {m.replace('QS.Statements.', 'QS.Proofs.') for m in modules if '.Statements.' in m}
    assert proofs <= modules
    assert check.closure(graph, proofs | tests) == modules, modules - check.closure(graph, proofs | tests)
    for label, roots in [('All statements',proofs), ('Tests',tests), ('Proof',{'QS.Proofs.Rigidity'}),
                         ('Witness',{'QS.Proofs.Rigidity_witness'}),
                         ('Both',{'QS.Proofs.Rigidity','QS.Proofs.Rigidity_witness'})]:
        reach = check.closure(graph, roots)
        print(label, len(roots), 'roots,', len(reach), 'including roots,', names(reach))
    print('Every QS.* module reached.')

    rev = {m:set() for m in graph}
    for m, ds in graph.items():
        for d in ds:
            rev[d].add(m)
    # Eight older rows have new source digests twice. The retirement corrects
    # stale inputs on int-RX, then the cutoff updates just PressureInputShape.
    repair = changed & {'QS.Proofs.FullSpeedTestChain'}
    first = changed - {'QS.Lib.PressureInputShape'} - repair
    last = cut if 'QS.Lib.PressureInputShape' in changed else set()
    assert last <= changed
    before, after, fix = (check.closure(rev, group) for group in (first, last, repair))
    for label, starts, targets in [('Retirement',first,before), ('Cutoff',last,after),
                                   ('Merge repair',repair,fix)]:
        print(label, len(starts), 'changed,', len(targets), 'rebuilds including themselves')
        for m in sorted(starts):
            print(' ',m, len(check.closure(rev,[m])))
    print('Retirement and cutoff overlap', len(before & after), 'additional for cutoff', len(after-before))
    combined = before | after | fix
    print('Additional for repair', len(fix-before-after), 'combined', len(combined))
    Path('swarm/X338/rebuild.txt').write_text(''.join(
        f'{m}\t{int(m in before)}\t{int(m in after)}\t{int(m in fix)}\n' for m in sorted(combined)))

    # check.py step 2
    hits = check.forbidden(project, files)
    assert not hits, hits
    print('Forbidden scan', len(files), 'files including QS.lean, no hits.')


if __name__ == '__main__':
    audit()
