# Last updated 2026-11-26 22:28 by X45
"""Strict fibre in any of X45's three coordinate systems, after eliminating the inverse of g."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys

from qslib import msolve, singular

LANE = Path(__file__).resolve().parents[1]
CASES = [(3, 7), (17818, 27374), (31984, 16887)]
MODES = ['core', 'lo', 'chain']
P = 65521


def export(mode, h, s, base):
    script = 'chain_chart.py' if mode == 'chain' else 'chart_fibre_ms.py'
    args = [sys.executable, str(LANE / 'prior' / script), str(h), str(s), str(P)]
    if mode != 'chain':
        args.append(mode)
    subprocess.run(args, env={**os.environ, 'X45_EXPORT': str(base)}, check=True)


def measure(base, timeout, rss, threads, expected_degree):
    inp = str(base) + '.ms'
    run = msolve.run_msolve(inp, timeout=timeout, mode='g2', linalg=2, threads=threads,
                            elim=1, elim_drl=2, max_rss_gb=rss, log_path=inp + '.log')
    print(run.summary(), flush=True)
    answer = run.answer
    if answer.status != msolve.BASIS or answer.eliminated != 1:
        raise RuntimeError('no complete elimination basis: ' + str(answer.reason))
    names = list(answer.variables[1:])
    assert names[0] == 'g'
    polys = answer.elimination_ideal()
    if not polys:
        raise RuntimeError('empty elimination list')
    meta = json.loads(Path(str(base) + '.json').read_text())
    code = [singular.ring(P, names), singular.ideal(polys, names, P, name='J'),
            'ideal Jzero=std(J+ideal(g));', singular.emit('dimension', 'dim(Jzero)'),
            singular.emit('length', 'vdim(Jzero)'),
            singular.emit('control', 'vdim(std(J+ideal(g-12345)))')]
    for name, poly in meta.items():
        code.append(singular.emit(name, 'vdim(std(Jzero+ideal(%s)))' % poly))
    output = singular.run('\n'.join(code), timeout=timeout, max_rss_gb=rss, log_path=inp + '.sing.log')
    print('special fibre', output.values, 'engine', output.reason, flush=True)
    if not output.ok or int(output.values['control']) != expected_degree:
        raise RuntimeError('missing fibre result or incorrect generic-point control')
    return int(output.values['length'])


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('directory', type=Path)
    ap.add_argument('index', type=int, choices=range(9))
    ap.add_argument('--generate-only', action='store_true')
    ap.add_argument('--toy', action='store_true')
    ap.add_argument('--threads', type=int, default=16)
    ap.add_argument('--rss', type=float, default=58)
    ap.add_argument('--timeout', type=int, default=5700)
    args = ap.parse_args()
    args.directory.mkdir(parents=True, exist_ok=True)
    h, s = CASES[args.index // 3]
    mode = MODES[args.index % 3]
    base = args.directory / ('toy' if args.toy else f'{mode}_{h}_{s}')
    if args.toy:
        msolve.write_input(str(base)+'.ms', ['g*x^2-g', 'zz*g-1'], P, ['zz','g','x'])
        Path(str(base)+'.json').write_text('{}')
    else:
        export(mode, h, s, base)
    if not args.generate_only:
        length = measure(base, args.timeout, args.rss, args.threads, 2 if args.toy else 536)
        if args.toy:
            assert length == 2


if __name__ == '__main__':
    try:
        main()
    except (RuntimeError, subprocess.CalledProcessError) as exc:
        print(exc, flush=True)
        sys.exit(3)
