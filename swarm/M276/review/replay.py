"""Reproduce the lane on temporary copies. Run at repo root through swarm/sw run M276."""
import sys, os, shutil, tempfile, time, runpy, io, contextlib, re
from pathlib import Path
src = Path('swarm/M276').resolve()
root = Path.cwd()
def run(script, args='', ref=None):
    before=time.monotonic()
    sys.argv=[script+'.py',*args.split()]
    buf=io.StringIO()
    sys.modules.pop("circlewave",None)
    with contextlib.redirect_stdout(buf):
        try:
            runpy.run_path("swarm/M276/"+sys.argv[0],run_name="__main__")
        except SystemExit as exc:
            assert exc.code==0
    out=buf.getvalue()
    print(script,args,round(time.monotonic()-before,2),'s',flush=True)
    assert 'FAIL' not in out
    def norm(s):
        return re.sub(r'(?:\b(?:time|seconds) [0-9.]+|\b[0-9.]+ s\b)','<T>',s).strip()
    if ref:
        expected=norm((src/(ref+'.txt')).read_text())
        data=norm(out)
        if data not in expected:
            import difflib
            print('DIFF',ref,'\n', '\n'.join(list(difflib.unified_diff(expected.splitlines(),data.splitlines(),n=0))[:8])[:1000])
        else: print('matches',ref,'ignoring times')
    for line in out.splitlines():
        if line.startswith(('LEFT ','RESULT','STAGE ','REMAINING','PASS','L1 =','gcd of the 3','   remaining factor')):
            print(line[:200])
    return out
with tempfile.TemporaryDirectory(dir=src/'review') as td:
    dest=Path(td)/'swarm/M276'
    dest.mkdir(parents=True)
    for f in src.glob('*.py'):
        shutil.copy(f,dest/f.name)
    (dest.parent/'X162').symlink_to(root/'swarm/X162')
    os.chdir(td)
    sys.path.insert(0,str(dest))
    try:
        for name in ['rows4','q2form','p5profiles','pairparts','rawcurl','nullbranch','nullcheck']:
            run(name,ref=name)
        run('nullconic',ref='nullconic_raw')
        for s in ['P4','P5','C43','C42','Q4','C43,C42','C43,Q4','C42,Q4']:
            run('nullelim',s,'nullelim_'+s if s.startswith('P') else None)
        for s in ('return','null','x1=0,-2','x1=0,1/2'):
            run('circlerank',s,'circlerank_'+(s if s!='x1=0,1/2' else 'sweep'))
        run('circlem1',ref='circlem1')
        run('circleA','return 2','circleA_runs')
    finally:
        os.chdir(root)
