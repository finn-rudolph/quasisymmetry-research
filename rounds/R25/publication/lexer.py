"""Build the independent Lean lexer check in a private temporary directory."""
from project import *
from replay import live_mem
import os, signal, time, sys, tempfile

def main():
    archive()
    tmp=WORK/'working'
    tmp.mkdir(exist_ok=True)
    env=dict(os.environ,LEAN_NUM_THREADS='1',PATH=str(Path.home()/'.elan/bin')+':'+os.environ['PATH'])
    prefix=subprocess.check_output(['lean','--print-prefix'],cwd=ROOT,env=env,text=True).strip()
    env['PATH']=prefix+'/bin:'+env['PATH']
    peak=0
    start=time.monotonic()
    def run(args,reject=False):
        nonlocal peak
        with subprocess.Popen(args,env=env,cwd=WORK,start_new_session=True,
                              stdout=subprocess.PIPE if reject else None,
                              stderr=subprocess.STDOUT if reject else None) as proc:
            while proc.poll() is None:
                current=live_mem()
                peak=max(current,peak)
                if current>3510000000:
                    os.killpg(proc.pid,signal.SIGTERM)
                    raise RuntimeError('scope memory guard')
                time.sleep(.10)
            status=proc.wait()
            if reject:
                msg=proc.stdout.read().decode()
                assert status and 'token ' in msg and '!=' in msg,msg
            elif status:raise RuntimeError(args)
    with tempfile.TemporaryDirectory(dir=tmp) as d:
        env['TMPDIR']=d
        d=Path(d)
        c=d/'lexer.c'
        binary=d/'lexer'
        run(['lean','-c',c,'LeanTokens.lean'])
        run(['leanc','-O2',c,'-o',binary])
        manifest=d/'paths'
        manifest.write_text('Test.lean\n')
        for folder in ['a','b','c']:
            (d/folder).mkdir()
        (d/'a/Test.lean').write_text('module\n/-! introduction -/\n/-- Definition -/\ndef n := "-- a /- b -/"\n')
        (d/'b/Test.lean').write_text('module\n/-! /- nested -/ -/\n/- note -/\ndef n := "-- a /- b -/" -- end\n')
        (d/'c/Test.lean').write_text('module\n/-! /- nested -/ -/\n/- note -/\ndef n := "-- a /- c -/" -- end\n')
        run([binary,d/'a',d/'b',manifest])
        run([binary,d/'a',d/'c',manifest],reject=True)
        print('PASS: accepts changed comments, rejects a change inside a string containing comment markers.',flush=True)
        paths=[ROOT/'QS.lean',*sorted((ROOT/'QS').rglob('*.lean'),key=lambda f:(f.stat().st_size,str(f)))]
        assert len(paths)==4607
        manifest.write_text(''.join(f'{f.relative_to(ROOT)}\n' for f in paths))
        run([binary,SRC,ROOT,manifest])
    print(f'Elapsed {time.monotonic()-start:.1f} s, sampled scope peak {peak/2**20:.1f} MiB.')

if __name__=='__main__':main()
