"""Replay stand-alone generators in a disposable copy, with a scope memory guard."""
from project import *
import os,time,signal,sys,resource,shlex
TMP=WORK/'working'
import tempfile
TMP.mkdir(exist_ok=True)
scratch=tempfile.TemporaryDirectory(dir=TMP) if __name__=='__main__' and sys.argv[1:] in (['all'],['index']) else None
BASE=Path(scratch.name) if scratch else TMP/'replay'
LP=BASE/'repository'
SCR=TMP/'tmp'
PY=MHD/'.venv/bin/python3'
ENV=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',TMPDIR=str(SCR),MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
cg=Path('/sys/fs/cgroup')/Path('/proc/self/cgroup').read_text().strip().split('::')[-1].lstrip('/')/'memory.stat'
def live_mem():
    fields={k:int(v) for k,v in (line.split() for line in cg.read_text().splitlines())}
    return fields['anon']+fields['file_mapped']+fields['kernel']

def observed():
    return {f.relative_to(LP):f.stat().st_mtime_ns for f in (LP/'QS').rglob('*.lean')}

writers=set()
def run(script,base=LP):
    before=observed()
    print(f'Running python3 {script}',flush=True)
    time0=time.monotonic()
    with subprocess.Popen([str(PY),*shlex.split(script)],env=ENV,cwd=base,start_new_session=True) as job:
        peak=0
        while job.poll() is None:
            current=live_mem()
            peak=max(peak,current)
            if current > 3510000000:
                print(f'Stopping for scope memory use: {current}',flush=True)
                os.killpg(job.pid,signal.SIGTERM)
                break
            time.sleep(.15)
        status=job.wait()
    print(f'Elapsed {time.monotonic()-time0:.1f} s, sampled scope peak {peak/2**20:.1f} MiB. Exit {status}.',flush=True)
    if status:raise RuntimeError(script)
    after=observed()
    assert before.keys() <= after.keys()
    outputs={p for p,t in after.items() if before.get(p)!=t}
    if outputs:
        for path in sorted(outputs):
            assert (LP/path).read_bytes()==(ROOT/path).read_bytes(),path
        writers.add(Path(script.split()[0]).name)
        print(f'PASS: {len(outputs)} output(s) match after {script} including any rewritten tables.',flush=True)
    else:
        assert script.startswith(('-c ', 'gen/baseline.py ')) or script.endswith((' --small',' --check')),script
    return outputs

def setup():
    SCR.mkdir(parents=True,exist_ok=True)
    BASE.mkdir(parents=True,exist_ok=True)
    shutil.copytree(ROOT/'gen',LP/'gen',dirs_exist_ok=True)
    if sys.argv[1:]==['index']:
        shutil.copytree(ROOT/'QS',LP/'QS')
        return
    for glob in ['Data/RowLift*.lean','Lib/Pressure*.lean','Defs/ConicFifthValues.lean',
                 'Data/*Speed*Convert.lean','Data/FullSpeedTestPole.lean']:
        for src in (ROOT/'QS').glob(glob):
            dst=LP/src.relative_to(ROOT)
            dst.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(src,dst)
    (LP/'QS/Proofs').mkdir(exist_ok=True)

def transverse(check=False):
    if check:run('gen/transverse.py --check',LP)
    else:run('gen/transverse.py --out QS',LP)

def compare_group(prefixes,d=LP/'QS'):
    outputs={f.relative_to(d) for f in d.rglob('*.lean') if f.stem.startswith(prefixes)}
    assert outputs
    for path in sorted(outputs):
        assert (d/path).read_bytes()==(ROOT/'QS'/path).read_bytes(),path
    print(f'PASS: {len(outputs)} files exactly match the publication copies.',flush=True)

def rank():
    (LP/'QS/Data').mkdir(parents=True,exist_ok=True)
    for task in ['rows --check','rows --emit','disk','face','orders','projection']:
        p,_,a=task.partition(' ')
        run(f'gen/rank_mixed_{p}.py {a}',LP)
    compare_group(('MixedArc','RankMixed','RankRowsSources'))

def rational():
    for task in ['projection','scalar','real']:
        run(f'gen/clock_rational_{task}.py')
    run('gen/fifth_bridge.py',LP)
    compare_group(('ClockRationalProjection','FifthBridge','FifthScalars'))

def pressure():
    for name in ['input_tables --check --emit','quartic_tables --check --emit','quartic_keys --emit']:
        script,flags=name.split(' ',1)
        run(f'gen/pressure_{script}.py {flags}')
    compare_group(('PressureInputRow3Data','PressureQuarticData','PressureQuarticKeyData'))

def disk():
    for script in ['clock_disk_input','clock_disk_q4','place_projection']:
        run(f'gen/{script}.py --emit')
    compare_group(('ClockDiskInput','PlaceProjection'))

def quartic():
    for script in ['fixed','circle','flow','pole','bound']:
        run(f'gen/quartic_{script}.py')
    compare_group('QuarticRigidity')

def shapes():
    archive()
    # Optional degree two sample is a scratch file, never part of QS/.
    # Run the archived script with its own output name against the same inputs.
    shutil.copyfile(SRC/'gen/conic_shapes.py', LP/'gen/baseline.py')
    run('gen/baseline.py --small')
    run('gen/conic_shapes.py --small')
    assert (LP/'scratch/FifthShapeTwo.lean').read_bytes()==(LP/'scratch/X333two.lean').read_bytes()
    print('PASS: optional --small output matches archived generator byte for byte.',flush=True)
    run('gen/conic_shapes.py')
    compare_group('FifthShape')

def speed():
    for script in ['conic_lower','conic_pivots','full_speed','full_speed_pivots','half_speed_test','half_speed_pivots']:
        run(f'gen/{script}.py')
    compare_group(tuple(f'{speed}Speed{table}' for speed in ('Third','Full','Half') for table in ('Pivots','LowerJets')))

def indexed():
    """Run exactly the documented commands in a second, complete QS copy."""
    from references import separator, expand
    import fnmatch
    assert scratch and __debug__
    start=time.monotonic()
    doc=(LP/'gen/README.md').read_text().split(separator)[0]
    # Test the examples, including --check on the supplied tables.
    examples=re.findall(r'^python3 (gen/\w+\.py [a-z -]+)$',doc,re.M)
    assert len(examples)==2
    for example in examples:run(example)
    written=set()
    commands=set()
    for line in doc.splitlines():
        if not line.startswith('| ['):continue
        _,cmd,out,_=line.split('|')
        m=re.fullmatch(r' \[(\w+\.py)\]\(\1\)(?: \x60([-a-zA-Z ]+)\x60)? ',cmd)
        assert m,cmd
        name,flags=m.groups()
        assert name not in commands
        commands.add(name)
        expected=set()
        for word in re.findall(r'\x60([A-Z][\w{},*]+)\x60',out):
            if word=='Transverse*':
                expected.update(p.relative_to(LP) for p in (LP/'QS/Data').glob('Transverse*.lean'))
            else:
                expected.update(Path('QS/Data')/(w+'.lean') for w in expand(word))
        if name=='transverse.py':
            expected.update(p.relative_to(LP) for p in (LP/'QS/Proofs').glob('Transverse*.lean')
                            if 'Generated by \x60gen/transverse.py\x60' in p.read_text()[:1000])
        elif name=='quartic_flow.py':
            expected.add(Path('QS/Proofs/QuarticRigidityEliminate.lean'))
        if name in ('quartic_circle.py','quartic_flow.py','quartic_pole.py'):
            expected.update(Path('QS/Data/QuarticRigidityJet'+s+'.lean') for s in ('Q2','C32'))
        assert expected,name
        actual=run('gen/'+name+(' '+flags if flags else ''))
        assert actual==expected,(name,actual-expected,expected-actual)
        print(f'PASS index row {name} -> {len(expected)} exact destinations.',flush=True)
        written.update(actual)
    assert commands=={f.name for f in (ROOT/'gen').glob('*.py')}-{'rowlift_laurent.py'}
    assert len(written)==173 and len(commands)==28
    def tree(folder):
        return {p.relative_to(folder) for p in folder.rglob('*') if p.is_file()}
    for d in ['QS','gen']:
        items=tree(LP/d)
        assert items==tree(ROOT/d)
        for item in items:assert (LP/d/item).read_bytes()==(ROOT/d/item).read_bytes(),item
    print(f'PASS: both examples and {len(commands)} index commands. {len(written)} distinct destinations, no changes to any bytes in QS/ or gen/. Elapsed {time.monotonic()-start:.1f} s.',flush=True)
    scratch.cleanup()

def run_all():
    assert scratch and __debug__
    start=time.monotonic()
    run('-c "import sys, flint, sympy;print(sys.version,flint.__version__,sympy.__version__)"')
    initial={p.relative_to(LP/'QS') for p in (LP/'QS').rglob('*.lean')}
    shapes()
    rank()
    rational()
    pressure()
    disk()
    quartic()
    speed()
    transverse()
    actual={p.relative_to(LP/'QS') for p in (LP/'QS').rglob('*.lean')}-initial
    assert len(actual)==173
    for path in sorted(actual|initial):
        assert (LP/'QS'/path).read_bytes()==(ROOT/'QS'/path).read_bytes(),path
    data={p for p in actual if p.parts[0]=='Data'}
    proofs=actual-data
    assert len(data)==149 and len(proofs)==24
    assert writers=={f.name for f in (ROOT/'gen').glob('*.py')}-{'rowlift_laurent.py'}
    print(f'PASS: {len(writers)} top-level writers run from disposable repository root. {len(actual)} regenerated files match byte for byte. Of these, {len(data)} data and {len(proofs)} proof modules.',flush=True)
    missing={f.relative_to(ROOT/'QS') for f in (ROOT/'QS/Data').rglob('*.lean')}-data
    print(f'Remaining {len(missing)} QS/Data modules supplied in Lean only:',flush=True)
    for p in sorted(missing):print(str(p),flush=True)
    transverse(check=True)
    print(f'PASS: direct transverse --check against regenerated modules. Whole replay elapsed {time.monotonic()-start:.1f} s.',flush=True)
    scratch.cleanup()

if __name__=='__main__':
    setup()
    if sys.argv[1]=='all':run_all()
    elif sys.argv[1]=='index':indexed()
    elif sys.argv[1]=='transverse':transverse('--check' in sys.argv)
    elif sys.argv[1]=='shapes':shapes()
    elif sys.argv[1]=='rank':rank()
    elif sys.argv[1]=='rational':rational()
    elif sys.argv[1]=='pressure':pressure()
    elif sys.argv[1]=='disk':disk()
    elif sys.argv[1]=='quartic':quartic()
    elif sys.argv[1]=='speed':speed()
    else:raise SystemExit('Specify targets')
