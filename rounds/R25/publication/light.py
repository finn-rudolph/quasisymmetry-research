"""Run local Lake builds for small targets only. Use one Lean thread."""
from project import ROOT,WORK,Path,subprocess
import os,sys,time,signal
os.chdir(ROOT)
env=dict(os.environ,LEAN_NUM_THREADS='1',PATH=str(Path.home()/'.elan/bin')+':'+os.environ['PATH'])
cg=Path('/sys/fs/cgroup')/Path('/proc/self/cgroup').read_text().strip().split('::')[-1].lstrip('/')/'memory.stat'
args=sys.argv[1:]
if args==['statements']:
    args=['.'.join(f.with_suffix('').parts) for d in ['QS/Defs','QS/Statements'] for f in sorted(Path(d).glob('*.lean'))]
elif not args: raise SystemExit('Specify targets')
print(f'Building {len(args)} explicit Lake target(s). LEAN_NUM_THREADS=1.',flush=True)
start=time.monotonic()
peak=0
with subprocess.Popen(['lake','build',*args],env=env,start_new_session=True) as job:
    while job.poll() is None:
        fields={k:int(v) for k,v in (line.split() for line in cg.read_text().splitlines())}
        # Anonymous pages plus mapped files and kernel memory. Do not include
        # unmapped disk cache accumulated by read operations in this scope.
        live=fields['anon']+fields['file_mapped']+fields['kernel']
        peak=max(peak,live)
        if live>3_660_000_000:
            print('Stopping this light build at the local guard',live,flush=True)
            os.killpg(job.pid,signal.SIGTERM)
            break
        time.sleep(0.25)
    status=job.wait()
print(f'Elapsed {time.monotonic()-start:.1f} s. Sampled scope peak (anonymous + mapped files + kernel): {peak/2**20:.1f} MiB. Exit {status}.')
sys.exit(status)
