"""Run M273's scripts on disposable copies, using the original measurement and two Lean trees."""
from pathlib import Path
from hashlib import sha256
from subprocess import check_output
import sys, time, shutil, tempfile

here = Path(__file__).resolve().parent
lane = here.parent
repo = lane.parents[1]
data = repo / 'scratch/M273/main'

def git(*args):
    return check_output(['git', *args], cwd=repo)

def run(script, *args):
    start = time.monotonic()
    out = check_output([sys.executable, d/script, *args], cwd=root)
    labels = [str(x).replace(str(root),'<copy>').replace(str(repo)+'/', '') for x in args]
    print(script, *labels, '%.2f s' % (time.monotonic()-start), flush=True)
    return out

def select(out, prefixes):
    for line in out.decode().splitlines():
        if line.startswith(prefixes):
            print(line)

with tempfile.TemporaryDirectory(dir=here) as tmp:
    root = Path(tmp)
    (root/'rounds').symlink_to(repo/'rounds')
    d = root/'swarm/M273'
    (d/'cluster').mkdir(parents=True)
    (d/'brief').mkdir()
    (root/'scratch/M273').mkdir(parents=True)
    for sub in ('brief', 'cluster', ''):
        for path in (lane/sub).glob('*.py'):
            shutil.copyfile(path, d/sub/path.name)
    files = git('ls-tree','-r','--name-only','5a74eef','lean-pressure/QS','lean-pressure/QS.lean')
    assert not git('diff','--name-only','--diff-filter=MD','5a74eef','--','lean-pressure/QS','lean-pressure/QS.lean')
    for f in files.decode().splitlines():
        if f.endswith('.lean'):
            (root/f).parent.mkdir(exist_ok=True,parents=True)
            (root/f).symlink_to(repo/f)
    print('Brief and task generation against 5a74eef')
    select(run('brief/coverage.py','--top','25'),('current','modules','sum','witness'))
    select(run('brief/register_extra.py'),('recorded','top 20'))
    select(run('brief/critical.py'),('longest',))
    print(run('brief/users.py','QS.Data.TransverseInvRawNormal','QS.Data.AlgStarMixed',
              'QS.Data.QuarticRigidityHalfSplitOUTU','QS.Proofs.PlaceMixtureJCheck',
              'QS.Lib.ClockOrdinaryPoleDivergentCheck').decode().strip())
    print(run('make_tasks.py').decode().strip())
    for name in ['main','smoke','giants']:
        t = 'cluster/tasks_'+name+'.txt'
        assert (lane/t).read_bytes() == (d/t).read_bytes()
    print('Task lists identical')
    if '--extract' in sys.argv or not (data/'modules').is_dir():
        sys.dont_write_bytecode = True
        import extract
        data = root/'measurement'
        sample_hash = extract.restore(data)
        print('Using referee numeric extract')
    else:
        sample_hash = sha256((data/'calib_tasks.txt').read_bytes()).hexdigest()
    run('cluster/pick_calib.py', data/'modules',d/'cluster/tasks_main.txt',d/'sample.txt')
    assert sha256((d/'sample.txt').read_bytes()).hexdigest() == sample_hash
    print('Calibration list identical')
    print('Records only at 64ecaf2')
    for s in ['build_table.py','companions.py','whatif.py']:
        (d/s).write_bytes(git('show','64ecaf2:swarm/M273/'+s))
    select(run('build_table.py'),('modules','recorded','== totals'))
    run('companions.py')
    for s in ['modules.tsv','companions.tsv']:
        assert (d/s).read_bytes() == git('show','64ecaf2:swarm/M273/'+s)
    print('Record tables identical')
    select(run('whatif.py'),('as the','after the','  ParticularAlgebraicity '))
    print('Measurement at fccaed0')
    for s in ['build_table.py','companions.py','whatif.py']:
        shutil.copyfile(lane/s,d/s)
    for s in git('diff','--name-only','--diff-filter=A','5a74eef','fccaed0','--','lean-pressure/QS').decode().splitlines():
        (root/s).symlink_to(repo/s)
    select(run('build_table.py','--measured',data/'modules'),('modules','recorded','== totals','Data modules'))
    run('companions.py')
    for s in ['modules.tsv','companions.tsv']:
        assert (d/s).read_bytes() == (lane/s).read_bytes()
    print('Measured tables identical')
    select(run('whatif.py','--measured'),('as the','after the','  ParticularAlgebraicity ','modules '))
    select(run('paths.py','QS.Proofs.ParticularAlgebraicity','QS.Data.TransverseInvRawNormal'),('shortest','  QS.'))
    run('register_times.py')
    out = run('analyze_main.py',data)
    orig = (lane/'main_analysis.txt').read_bytes()
    print('Analysis identical in order:',out==orig)
    assert sorted(out.splitlines()) == sorted(orig.splitlines())
    print('Analysis identical as a multiset of lines')
