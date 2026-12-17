"""Reuse selected compiled pressure modules. Lake still checks the dependency traces.

Run inside the private lean-pressure directory, before invoking Lake.
Each donor must be a completed pressure project with the same toolchain.
Pass shell-style patterns relative to QS, for example 'Lib/PressureQuartic*'.
"""

from filecmp import cmp
from fnmatch import fnmatchcase
from pathlib import Path
import shutil
import sys


def overlay(donor, patterns):
    for name in ('lean-toolchain', 'lakefile.toml', 'lake-manifest.json'):
        if not cmp(donor / name, name, shallow=False):
            raise ValueError(f'Incompatible project file {name}')
    cache = Path('.lake/build')
    lib = cache / 'lib/lean'
    count = 0
    for olean in (donor / lib / 'QS').rglob('*.olean'):
        stem = olean.relative_to(donor / lib).with_suffix('')
        if not any(fnmatchcase(str(stem.relative_to('QS')), p) for p in patterns):
            continue
        source = stem.with_suffix('.lean')
        if not source.is_file() or not (donor / source).is_file():
            continue
        if not cmp(donor / source, source, shallow=False):
            continue
        if not olean.with_suffix('.trace').is_file():
            continue
        for directory in (lib, cache / 'ir'):
            base = directory / stem
            base.parent.mkdir(parents=True, exist_ok=True)
            for artifact in (donor / base.parent).glob(base.name + '.*'):
                if artifact.is_file() and not artifact.is_symlink():
                    shutil.copy2(artifact, base.parent / artifact.name)
        count += 1
    if not count:
        raise ValueError('No matching modules with compiled artifacts')
    print(f'Copied {count} modules with matching sources for Lake to check.')


if __name__ == '__main__':
    overlay(Path(sys.argv[1]), sys.argv[2:])
