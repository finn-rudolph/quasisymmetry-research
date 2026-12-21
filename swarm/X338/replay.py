"""Reproduce the register's generators under lean-pressure/scratch, from the checkout root.

SW_MEM_GB=4 SW_TIMEOUT=3600 swarm/sw run X338 -u swarm/X338/replay.py

A generator has to succeed and actually write the files. Compare all its Lean
outputs (including proof wrappers) and require complete coverage of QS/Data.
"""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

root = Path.cwd()
lp = root / 'lean-pressure'
jobs = """rowlift_cert natural C,M,N --emit
pressure_input_tables --emit
pressure_quartic_tables --emit
pressure_quartic_keys --emit
quartic_release --emit
clock_disk_input --emit
clock_disk_q4 --emit
quartic_example --emit
clock_quadratic_example --emit
clock_profile
clock_profile_shared
clock_profile_steps
clock_sylvester
clock_rational_projection
clock_rational_scalar
clock_rational_real
place_projection --emit
place_spin_lift --emit
place_affine
place_mixture_half
place_mixture_linear
place_mixture_end
alg_star
alg_star_axes
alg_star_mixed
large_tilt_series
rank_mixed_rows --emit
rank_mixed_disk
rank_mixed_face
rank_mixed_orders
rank_mixed_projection
transverse --out lean-pressure/QS
projected_cert certificates.json
projected_convert certificates.json
projected_half_convert certificates.json
projected_third_convert certificates.json
projected_pole
conic_fifth
conic_lower
full_speed
half_speed_test
conic_pivots
full_speed_pivots
half_speed_pivots
conic_shapes
fifth_kinematics
fifth_projection
fifth_bridge""".splitlines()


def replay(tmp):
    (tmp / 'swarm').symlink_to(root / 'swarm', target_is_directory=True)
    package = tmp / 'lean-pressure'
    qs = package / 'QS'
    shutil.copytree(lp / 'gen', package / 'gen')
    shutil.copyfile(lp / 'STATEMENTS.md', package / 'STATEMENTS.md')
    # Start with no data files. Some generators read the library or definitions.
    shutil.copytree(lp / 'QS', qs, ignore=shutil.ignore_patterns('Data', 'Tests'))
    (qs / 'Data').mkdir()
    (qs / 'Defs/ConicFifthValues.lean').unlink()

    def stamps():
        return {p.relative_to(package): p.stat().st_mtime_ns for p in qs.rglob('*.lean')}

    def run(script, *args, **kw):
        subprocess.run([sys.executable, '-u', script, *args], cwd=tmp, check=True, **kw)

    before, outputs = stamps(), set()
    for job in jobs:
        name, *args = job.split()
        print('Running', job, flush=True)
        start = time.monotonic()
        if name == 'projected_cert':
            with (tmp / 'certificates.json').open('wb') as out:
                run('swarm/X313/certificates.py', '--json', stdout=out)
        run('lean-pressure/gen/' + name + '.py', *args)
        if name == 'quartic_release':
            assert (lp / 'STATEMENTS.md').read_bytes() == (package / 'STATEMENTS.md').read_bytes()
        after = stamps()
        changed = {f for f in after if after[f] != before.get(f)}
        assert changed and before.keys() <= after.keys(), (job, before.keys() - after.keys())
        for f in sorted(changed):
            if not (lp / f).exists() or (lp / f).read_bytes() != (package / f).read_bytes():
                subprocess.run(['diff', '-q', lp / f, package / f])
                raise ValueError(f'{name}: missing or different {f}')
        outputs.update(changed)
        before = after
        print('Matched', name, len(changed), 'files in', round(time.monotonic()-start, 2), 's', flush=True)
    data = {f.relative_to(lp) for f in (lp / 'QS/Data').glob('*.lean')}
    assert data <= outputs, data - outputs
    assert Path('QS/Defs/ConicFifthValues.lean') in outputs
    print('PASS', len(jobs), 'generators,', len(data), 'data modules,', len(outputs), 'outputs')


if __name__ == '__main__':
    assert __debug__
    scratch = lp / 'scratch'
    scratch.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=scratch) as work:
        replay(Path(work))
