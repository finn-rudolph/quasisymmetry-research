"""Prepare the private 375a79e tree. Preflight and Slurm use the same selection.

By default extract to temporary storage. Use --install in a new job project directory.
Donors and digests are from rounds/{R24,pressure-verification}/JOBS.md.
"""
import argparse
from collections import Counter
from filecmp import cmp
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


JOIN = '375a79e300c0ad833744e41048a784043860a3d0'
STAGE2 = '1c07432fa9167d662bc5356fab7c6c22286f4f49'
CLOCK = '95f28bbe45155cf6085d81273fcf40ec9ae2cc7c'


def verify(path, expected):
    digest = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            digest.update(chunk)
    if digest.hexdigest() != expected:
        raise SystemExit(f'SHA-256 mismatch for {path}: {digest.hexdigest()}')
    print(f'{expected}  {path.name}', flush=True)


def require_line(log, line):
    with log.open(errors='replace') as f:
        if not any(s.rstrip('\n') == line for s in f):
            raise SystemExit(f'{log}: missing {line!r}')


def compare(project, name):
    if not cmp(project / name, name, shallow=False):
        raise SystemExit(f'{project}: incompatible {name}')


def select(root, work):
    # X190 remains the integrated pass guard. The X261 combined attempt
    # supplied stage 1 to stage2; never overlay the failed attempt itself.
    old = root / 'out/ORCH/checkX190'
    check = 'Integrated check X190 e24390a8445dc273042534fe5c982b09494e696e'
    require_line(old / 'slurm-33126660.out', check + ', attempt run-33126660-0')
    require_line(old / 'slurm-33126660.out', check + ' passed.')
    require_line(old / 'run-33126660-0/project/lean-pressure/../../check.log', '  PASS')
    require_line(root / 'out/X261/combined/slurm-33577967.out',
                 'X261/combined fc8f27f1422e2edb5eb3c2c93e924436a83b3f40, attempt run-33577967-3')
    verify(root / f'in/ORCH-X261-{STAGE2}.tar',
           'ba71436ffcade8a14f171754d6ed8b26844fc45faeccb1d7e3c297b38499fe90')

    sources = list(Path('QS').glob('*/*.lean'))
    selected = {}
    builds = {}

    def donor(job, attempt, revision, prefixes, required, sha=None):
        directory = root / 'out' / job
        log = directory / ('slurm-' + attempt.split('-')[0] + '.out')
        # If Slurm appended earlier starts, only the last attempt can qualify.
        lines = log.read_text(errors='replace').splitlines()
        start = f'{job} {revision}, attempt run-{attempt}'
        last = next((i for i in reversed(range(len(lines))) if ', attempt run-' in lines[i]), None)
        if last is None or lines[last] != start:
            raise SystemExit(f'{log}: missing final attempt {start}')
        passed = f'Target checks {job.split("/")[0]} {revision} passed.'
        if passed not in lines[last:]:
            raise SystemExit(f'{log}: missing {passed}')
        if job == 'X261/stage2' and not any(s.startswith('Project cache 33577967,') for s in lines[last:]):
            raise SystemExit(f'{log}: missing stage 1 cache')
        project = directory / f'run-{attempt}/project/lean-pressure'
        for name in ('lean-toolchain', 'lakefile.toml', 'lake-manifest.json'):
            compare(project, name)
        if job == 'X270/clock':
            for key in 'XN XL XT PN PL PT A M B WN WL'.split():
                compare(project, f'QS/Lib/PressureQuarticKey{key}.lean')
        build = project / '.lake/build'
        if sha:
            print(f'Checking {job} run-{attempt} archive', flush=True)
            archive = project / '.lake/cached-build.tar'
            verify(archive, sha)
            dest = work / attempt
            dest.mkdir()
            # Retain lib/lean and ir only for the requested family.
            subprocess.run(['tar', '-xf', archive, '-C', dest, '--wildcards',
                            f'build/*/QS/*/{prefixes[0]}*'], check=True)
            build = dest / 'build'
        builds[job] = build
        matches = set()
        for source in sources:
            if not source.stem.startswith(prefixes):
                continue
            obj = build / 'lib/lean' / source.with_suffix('.olean')
            if not all(p.is_file() and not p.is_symlink() and p.stat().st_size
                       for p in (obj, obj.with_suffix('.trace'))):
                continue
            original = project / source
            if original.is_file() and cmp(original, source, shallow=False):
                matches.add(source.with_suffix(''))
        for key in required.split():
            if Path('QS') / key not in matches:
                raise SystemExit(f'{job} run-{attempt}: missing matching build of QS/{key}')
        print(f'{job} run-{attempt}: {len(matches)} matching modules', flush=True)
        for stem in matches:
            selected[stem] = job

    donor('X270/clock', '33517375-2', CLOCK, ('',),
          'Lib/ClockDiskInputFiveCompare Data/ClockHarmonicMatchedLast Lib/ClockOrdinaryPoleDivergentCheck')
    donor('X261/stage2', '33677465-0', STAGE2,
          ('Transverse', 'Rank', 'MixedArc', 'BinormalSliceRigidity', 'OneCircle'),
          'Data/TransverseInvSignedForms Data/TransverseInvScaledRows Data/TransverseAlgTaylorRows')
    donor('X310/section', '33547450-0', '5b52491ad69c1e6d41f1ff24d560f663c055c4d4',
          ('HorizonSection', 'IndependentClockDimension', 'ShellCut'), 'Lib/HorizonSectionCheck')
    donor('X310/clock', '33547453-0', '20d437549e99d8e48903b6e8ff9fa8c3d939e69a',
          ('ClockUnitPlace',), 'Lib/ClockUnitPlaceChecks')
    donor('X308/balanced', '33424971-1', '4fccae11cc58dad04c018e3c9d4b938477b18fa0',
          ('Place', 'ParticularPlace'), 'Proofs/PlaceMixtureJCheck')
    donor('X254/endpoints', '33459110-0', CLOCK, ('QuarticRigidity',),
          'Data/QuarticRigidityFullFifth Proofs/QuarticRigidityHalfLast')
    donor('X299/application', '33527830-0', 'b59fccc3b2d17a37c44df6f8af1105ca8cc0877f',
          ('CubicExample', 'QuarticExample', 'ParticularAlgebraicity_witness',
           'CubicFirstExclusion_witness', 'ParticularPlaces_witness', 'ParticularConics_witness'),
          'Proofs/CubicExampleRows')
    donor('X271/grouped', '33419023-0', 'a37c6df5be7ea9069f26ebf3a60c1ac5b0a13cec',
          ('Alg',), 'Proofs/AlgStarDirect',
          'f8e36726ae3f3b922cdae043b203819b7cc73215db10dac73408be92d220d55d')
    donor('X272/reads', '33426199-0', '4cf858bf3419c729084d8b24ae6b765c8b3560b5',
          ('TransverseCenter',), 'Proofs/TransverseCenterRightDirect',
          '1ae5f3e4faad26d44fd940347d58062c1b385d331c4cb4f0a038aad152f9fcc7')
    donor('X309/reads', '33424912-0', '2a6e90110797adf969b3217ca63c37a7d5df4e26',
          ('AlgIsotropicCheck',), 'Proofs/AlgIsotropicCheck',
          '546b0f49c2c8b243e7319301537baae4f6806d4bcf46f7abc4bf5b2bb0a736ad')
    counts = Counter(selected.values())
    for job in builds:
        print(f'{job}: {counts[job]} selected after overlays')
    print(f'{len(selected)} of {len(sources)} modules selected, subject to Lake freshness.')
    return builds, selected


def install(builds, selected):
    # Copy each module just once, including traces, hashes and IR from the
    # same donor. Never mix sidecars between overlapping caches.
    copied = 0
    for job, build in builds.items():
        for part in ('lib/lean', 'ir'):
            for artifact in (build / part / 'QS').glob('*/*.*'):
                relative = artifact.relative_to(build / part)
                stem = relative.with_name(relative.name.split('.')[0])
                if selected.get(stem) != job or artifact.is_symlink() or not artifact.is_file():
                    continue
                target = Path('.lake/build') / part / relative
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(artifact, target)
                if part == 'lib/lean' and artifact.suffix in ('.olean', '.trace'):
                    copied += 1
    if copied != 2 * len(selected):
        raise SystemExit('Incomplete copy of compiled modules and traces')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repo', type=Path)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--install', action='store_true')
    modes.add_argument('--stdin', action='store_true', help='preflight before staging the join archive')
    args = parser.parse_args()
    root = args.repo.resolve().parent
    with TemporaryDirectory() as tmp:
        work = Path(tmp).resolve()
        project = Path.cwd() if args.install else work
        if any(project.iterdir()):
            raise SystemExit(f'Expected an empty project directory: {project}')
        archive = root / f'in/ORCH-X261-{JOIN}.tar'
        if args.stdin:
            archive = work / archive.name
            with archive.open('wb') as f:
                shutil.copyfileobj(sys.stdin.buffer, f)
        verify(archive, '55ab32902a757bd6a7061ce76a0b5045e8be2d8551d541579904c122afa1061f')
        subprocess.run(['tar', '-xf', archive, '-C', project], check=True)
        os.chdir(project / 'lean-pressure')
        builds, selected = select(root, work)
        if args.install:
            install(builds, selected)
