"""Generate the audit input, run Export.lean and fingerprint the loaded olean files."""
from collections import defaultdict
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import time

from graph import require

HERE = Path(__file__).resolve().parent
PKG = HERE.parents[1] / 'lean-pressure'
SCRATCH = PKG / 'scratch/X235'
CHECK = PKG / '.lake/check'
RING = 'QS.ParticularAlg.Disk.Ring'
ALLOWED = {'propext', 'Quot.sound', 'Classical.choice'}


def digest(path):
    with open(path, 'rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def inputs():
    require(not (PKG / 'comparator.json').exists(), 'review comparator challenge exclusions')
    files = [PKG / 'QS.lean']
    for directory, dirs, names in os.walk(PKG / 'QS'):
        dirs.sort()
        files.extend(Path(directory) / n for n in sorted(names) if n.endswith('.lean'))
    paths = [p.relative_to(PKG) for p in files]
    modules = ['Lean'] + ['.'.join(p.with_suffix('').parts) for p in paths
                          if not p.is_relative_to('QS/Tests')]
    statements = sorted(p for p in paths if p.is_relative_to('QS/Statements'))
    register = (PKG / 'STATEMENTS.md').read_text().splitlines()
    for path in statements:
        row, = [line for line in register if line.startswith(f'| `{path}` |')]
        state, sha = [col.strip() for col in row.split('|')[-3:-1]]
        require(state.startswith('frozen ') and digest(PKG / path) == sha, str(path))
        require(re.fullmatch('[A-Za-z0-9_]+', path.stem), f'review statement {path}')
    proofs = [f'QS.{p.stem}.proof' for p in statements]
    require(len(proofs) == len(set(proofs)) == 88 and
            sum('_witness' in p for p in proofs) == 44, 'expected 44 main and 44 witness')
    return modules, proofs + [RING, RING + '.mk']


def export(directory, modules, targets, env=None, expect_error=None):
    mods, roots, output = [directory / n for n in ('modules', 'roots', 'graph.tsv')]
    for file, lines in [(mods, modules), (roots, targets)]:
        file.write_text(''.join(n + '\n' for n in lines))
    cmd = ['lean', '--run', HERE / 'Export.lean', mods, roots, output]
    if expect_error:
        p = subprocess.run(cmd, text=True, capture_output=True, env=env)
        require(p.returncode > 0 and expect_error in p.stdout + p.stderr, p.stdout + p.stderr)
        print('as expected:', expect_error, 'exit', p.returncode)
    else:
        subprocess.run(cmd, check=True, env=env)
    return output


def stock(path):
    ax, proof = defaultdict(list), {}
    for line in path.read_text().splitlines():
        tag, *fields = line.split('\t')
        if tag == 'AX':
            m, n, axs = fields
            ax[n].append((m, set(axs.split(',')) if axs else set()))
        elif tag == 'PROOF':
            n, opens = fields
            require(n not in proof, f'duplicate stock root {n}')
            proof[n] = opens.split(',') if opens else []
        else:
            raise ValueError(f'bad stock record {tag}')
    return ax, proof


def fingerprint(output):
    # A single digest over records in Lean's module and file order. Omit absolute paths.
    start = (CHECK / 'Axioms.lean').stat().st_mtime_ns
    manifest = SCRATCH / 'oleans.sha256'
    total = count = 0
    with manifest.open('w') as out:
        for line in Path(str(output) + '.files').read_text().splitlines():
            mod, file = line.split('\t')
            path = Path(file)
            st = path.stat()
            require(st.st_mtime_ns <= start, f'{mod} newer than stock audit')
            if mod == 'QS' or mod.startswith('QS.'):
                expected = PKG / '.lake/build/lib/lean' / mod.replace('.', '/')
                require(path.resolve() == expected.parent / path.name and
                        path.name.startswith(expected.name + '.olean'), f'QS outside project {mod}')
            sha = digest(path)
            require(path.stat() == st, f'file changed under audit at {mod}')
            print(sha, mod, path.name, file=out)
            total += st.st_size
            count += 1
    print('olean files', count, 'bytes', total, 'manifest sha256', digest(manifest))


def main():
    require(Path.cwd() == PKG, 'run from lean-pressure via swarm/sw lean-pressure ... lake env')
    SCRATCH.mkdir(parents=True, exist_ok=True)
    print('start', time.time(), flush=True)
    subprocess.run(['lean', '--version'], check=True)
    modules, targets = inputs()
    output = export(SCRATCH, modules, targets)
    print('export end', time.time(), flush=True)
    for p in [SCRATCH / 'modules', SCRATCH / 'roots', output]:
        print(p.name, p.stat().st_size, digest(p), flush=True)
    fingerprint(output)
    print('end', time.time())


if __name__ == '__main__':
    try:
        main()
    except subprocess.CalledProcessError as e:
        print('unfinished, child exit', e.returncode, file=sys.stderr)
        sys.exit(3)
