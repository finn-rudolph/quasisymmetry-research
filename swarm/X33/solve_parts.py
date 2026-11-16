"""Bounded local msolve probe from checked input parts, without a large file.

Run through swarm/sw run X33; the child inherits pinned CPUs and memory cap.
The solver reads an anonymous, seekable memory file. No installation/network.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import resource
import subprocess
import time

LANE = Path(__file__).resolve().parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('manifest')
    ap.add_argument('--seconds', type=int, default=30)
    ap.add_argument('--tag', required=True)
    args = ap.parse_args()
    if not 1 <= args.seconds <= 600 or re.fullmatch(r'[A-Za-z0-9_-]+', args.tag) is None:
        raise ValueError('Invalid local bounds or tag')
    path = Path(args.manifest).resolve()
    if not path.is_relative_to(LANE):
        raise ValueError('Input must be in X33')
    manifest = json.loads(path.read_text())
    pieces = []
    for record in manifest['stream']['parts']:
        part = (path.parent / record['file']).resolve()
        if not part.is_relative_to(LANE):
            raise ValueError('Part outside lane')
        data = part.read_bytes()
        assert len(data) == record['bytes']
        assert hashlib.sha256(data).hexdigest() == record['sha256']
        pieces.append(data)
    data = b''.join(pieces)
    assert len(data) == manifest['stream']['bytes']
    assert hashlib.sha256(data).hexdigest() == manifest['stream']['sha256']
    output = LANE / 'runs' / args.tag
    log = output.with_suffix('.solve.txt')
    basis = output.with_suffix('.gb.txt')
    # msolve seeks while parsing and cannot consume an ordinary input pipe.
    # A memfd is seekable and stores no oversized artifact in the repository.
    input_fd = os.memfd_create('X33-solver-input', flags=0)
    with os.fdopen(os.dup(input_fd), 'wb') as handle:
        handle.write(data)
    os.lseek(input_fd, 0, os.SEEK_SET)
    # Bound every child-created artifact, including an unexpectedly large basis.
    resource.setrlimit(resource.RLIMIT_FSIZE, (1_800_000, 1_800_000))
    command = ['timeout', str(args.seconds), 'msolve', '-f', f'/proc/self/fd/{input_fd}',
               '-o', str(basis), '-g', '1', '-t', '6', '-v', '2']
    started = time.monotonic()
    with log.open('wb') as handle:
        result = subprocess.run(command, pass_fds=(input_fd,), stdout=handle, stderr=subprocess.STDOUT)
    os.close(input_fd)
    report = {'manifest': str(path.relative_to(LANE)),
              'input_sha256': manifest['stream']['sha256'], 'prime': manifest.get('prime'),
              'command': command, 'returncode': result.returncode,
              'seconds': round(time.monotonic() - started, 3),
              'log': str(log.relative_to(LANE)), 'basis': str(basis.relative_to(LANE)),
              'interpretation': 'Inspect basis and status; timeout/crash is no decision. Input scope remains that of manifest.'}
    output.with_suffix('.status.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report), flush=True)
    return result.returncode


if __name__ == '__main__':
    raise SystemExit(main())
