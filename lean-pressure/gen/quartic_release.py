"""Reproduce the finite calculations for 23 in an empty scratch tree.

swarm/sw run X254 lean-pressure/gen/quartic_release.py --check
Use --emit to install the regenerated files and update their draft rows.
"""
import argparse
from hashlib import sha256
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

LP = Path(__file__).resolve().parents[1]
COMMAND = 'swarm/sw run X254 lean-pressure/gen/quartic_release.py --emit'
# The only generated applications. In particular no endpoint link is written.
APPLICATIONS = {'Eliminate', 'HalfSummary', 'FullSummary'}
STAGES = ['circle', 'zero', 'flow', 'pole', 'bound', 'rigidity', 'pivots', 'last', 'half_split']


def generate(tmp):
    shutil.copytree(LP / 'gen', tmp / 'gen', ignore=shutil.ignore_patterns('__pycache__'))
    (tmp / 'QS/Proofs').mkdir(parents=True)
    (tmp / 'QS/Data').mkdir()
    shutil.copyfile(LP / 'QS/Data/RowLiftBase.lean', tmp / 'QS/Data/RowLiftBase.lean')
    for stage in STAGES + ['verify_half']:
        print('Running', stage, flush=True)
        subprocess.run([sys.executable, tmp / f'gen/quartic_{stage}.py'], check=True)


def outputs(tmp):
    files = sorted(p.relative_to(tmp) for p in (tmp / 'QS').glob('*/QuarticRigidity*.lean'))
    assert {p.stem.removeprefix('QuarticRigidity') for p in files if p.parent.name == 'Proofs'} == APPLICATIONS
    rows = []
    for path in files:
        data = (tmp / path).read_bytes()
        assert len(data) < 2_000_000, path
        text = data.decode()
        assert not re.search(r'\b(sorry|admit)\b', text), path
        if path.parent.name == 'Data':
            assert '\nimport ' not in text and '@[expose] public section' in text, path
            namespace = re.search(r'^namespace (\S+)', text, re.M)[1]
            names = re.findall(r'^(?:theorem|lemma) (\S+)', text, re.M)
            if not names:
                names = re.findall(r'^def (\S+)', text, re.M)
            key = names[0] if len(names) == 1 else f'{names[0]} … {names[-1]}'
            rows.append(f'| `{path}` | `{namespace}`, `{key}` | `{COMMAND}` | 23, kernel checks | draft X254 | {sha256(data).hexdigest()} |')
    return files, rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--emit', action='store_true')
    args = parser.parse_args()
    (LP / 'scratch').mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=LP / 'scratch') as work:
        tmp = Path(work) / 'lean-pressure'
        generate(tmp)
        files, rows = outputs(tmp)
        register = LP / 'STATEMENTS.md'
        lines = register.read_text().splitlines()
        old = [s for s in lines if s.startswith('| `QS/Data/QuarticRigidity')]
        stale = {p.relative_to(LP) for p in (LP / 'QS/Data').glob('QuarticRigidity*.lean')} - set(files)
        if stale:
            raise SystemExit(f'Unexpected files: {sorted(stale)}')
        if args.emit:
            assert all('| draft X254 |' in s for s in old), 'Do not replace reviewed rows'
            for path in files:
                shutil.copyfile(tmp / path, LP / path)
            lines = [s for s in lines if s not in old]
            while not lines[-1]:
                lines.pop()
            register.write_text('\n'.join(lines + rows) + '\n')
        else:
            assert old == rows, 'Register differs'
            for path in files:
                assert (tmp / path).read_bytes() == (LP / path).read_bytes(), path
        print('Installed' if args.emit else 'Matched', len(rows), 'data modules and',
              len(APPLICATIONS), 'generated applications')


if __name__ == '__main__':
    main()
