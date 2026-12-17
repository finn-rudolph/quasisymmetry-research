"""After a successful pressure check.sh, emit the 88 type checks for Lean.

Run from lean-pressure. The ordinary audit allows work in progress. For a
release also require a complete register and axiom report with no admissions.
"""
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path.cwd()))
import check


def targets():
    rows, problems = check.read_register('.')
    if problems:
        sys.exit('\n'.join(problems))
    names = []
    for path, row in rows.items():
        if not path.startswith('QS/Statements/'):
            continue
        name = Path(path).stem
        if not re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*', name) or row['decls'].strip('`') != 'QS.' + name:
            sys.exit('Check the declaration name for ' + path)
        if row['state'] != 'frozen' or row['sha'] != check.sha256(path):
            sys.exit('Unverified statement ' + path)
        names.append(name)
    if len(set(names)) != 88 or sum('_witness' in n for n in names) != 44 or 'PressureRigidity' not in names:
        sys.exit('Expected all 44 pressure statements and 44 witnesses')
    return sorted(names)


def verify(lines, names):
    pending = {f'QS.{n}.proof': f'QS.Proofs.{n}' for n in names}
    for line in lines:
        cells = line.rstrip('\n').split('\t')
        if cells[0] == 'PROOF' and len(cells) == 3 and not cells[2]:
            continue
        if cells[0] != 'AX' or len(cells) != 4:
            sys.exit('Unexpected or unfinished audit entry ' + line[:200])
        _, module, decl, axioms = cells
        extra = set(filter(None, axioms.split(','))) - check.STD_AXIOMS
        if extra:
            sys.exit(f'{decl} depends on {sorted(extra)}')
        if decl in pending and pending[decl] == module:
            del pending[decl]
    if pending:
        sys.exit('Missing audited proofs in the expected modules ' + ', '.join(sorted(pending)))


def emit(names):
    print('module')
    for n in names:
        print(f'import QS.Statements.{n}')
        print(f'import QS.Proofs.{n}')
    for n in names:
        print(f'example : QS.{n} := @QS.{n}.proof')


if __name__ == '__main__':
    expected = targets()
    with Path('.lake/check/axioms.out').open() as report:
        verify(report, expected)
    emit(expected)
