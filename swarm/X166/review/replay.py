"""Run selected X166 programs in a temporary checkout, sequentially via swarm/sw run X166."""
from pathlib import Path
import subprocess as sp, sys, time, tempfile, shutil, json, re, math
root=Path.cwd()
src=Path('swarm/X166')
audit="""check.py
drift_check.py
conditioning.py --fine
controls.py --fine
well_check.py
band_check.py
cusp.py
band_compare.py
audit.py decisions
audit.py fits
audit.py paths
compare.py prescreen prescreen_fine prescreen_check
action.py --summary --out action_check.json
moment.py --summary
waveform.py --summary waveform_six waveform_six_fine
drift_audit.py bounce bounce_fine bounce_check
response_audit.py
redesign_audit.py
precession_audit.py precession_primary_fine precession_new_fine --base precession_primary precession_new
precession_audit.py precession_restore_fine --restore --origin precession_primary_fine --base precession_restore --old precession_primary_fine precession_new_fine
step_audit.py reversal_steps reversal_steps_fine --restore restored_steps
step_audit.py tip_steps tip_steps_fine --restore tip_restored
step_audit.py range_steps range_steps_fine --restore range_restored
orbit_audit.py orbit_base orbit_fine --tip tip_steps_fine
stress_audit.py stress stress_fine
euclidean_audit.py euclidean_base euclidean_fine
phase_audit.py
phase_range_audit.py"""
calc="""hsx.py
metric.py example.json --refine --gradient
mirror.py annulus.json --refine --gradient
advance.py annulus.json --refine --gradient
radial_phase.py --fine
metric_check.py
advance_check.py
mirror_check.py
horizon_check.py
tip_check.py
phase.py --grid fine --nq 192 --out phase_steps_fine.json
phase_range.py --grid fine --nq 192 --out phase_range_fine.json
reversal_design.py --restore phase_range_fine --grid fine --names local_range --labels 2048 --out phase_range_restored.json
stress.py --file phase_range_restored --names local_range --grid fine --fine --lines 12 --pitches 56 --out phase_stress_fine.json
phase_range_audit.py"""
field="""orbit.py --grid base --turns 32 --names origin E response joint root capped tip tipcap --lines 12 --pitches 48 --out orbit_base.json
orbit_audit.py orbit_base orbit_fine --tip tip_steps_fine
euclidean.py --turns 32 --labels 4 --pitches 5 --names joint tip range --grid base --out euclidean_base.json
euclidean_audit.py euclidean_base euclidean_fine
band_survey.py --out band_survey.json
band_compare.py"""
extra="""band_margin.py
band_survey.py --hsx --fine --out band_hsx_fine.json
tip.py --nq 192 --half 960 --grid fine --tol 2e-12 --out tip_steps_fine.json
reversal_design.py --restore tip_steps_fine --names tip tipcap --grid fine --labels 2048 --out tip_restored.json
step_audit.py tip_steps tip_steps_fine --restore tip_restored
range_design.py --grid fine --nq 144 --half 896 --tol 2e-12 --out range_steps_fine.json
reversal_design.py --restore range_steps_fine --grid fine --labels 2048 --names range --out range_restored.json
step_audit.py range_steps range_steps_fine --restore range_restored"""
provenance="""source_tables.py
audit_links.py"""
def diff(a,b):
    if isinstance(a,dict):
        if a.keys()!=b.keys():
            print('extra', {k:str(a[k])[:120] for k in a.keys()-b.keys()},'missing',b.keys()-a.keys())
            if b.keys()-a.keys() or a.keys()-b.keys()!={'range_file'}:
                failures.append('schema '+cmd)
        for k in a:
            if k in b and not re.search('time|seconds|elapsed|wall|secs',k):
                yield from diff(a[k],b[k])
    elif isinstance(a,list):
        for x,y in zip(a,b,strict=True): yield from diff(x,y)
    elif isinstance(a,(float,int)): yield abs(a-b)/max(1,abs(b))
    else: assert a==b
tracked=set(sp.check_output(['git','ls-files'],text=True).splitlines())
linked=set()
for doc in src.glob('*.md'):
    if doc.name=='REVIEW.md': continue
    for target in re.findall(r'(?<!\\big)\]\(([^()\s]+)\)',doc.read_text()):
        if '://' not in target:
            part=target.split('#')[0]
            linked.add(str(((src/part if part else doc).resolve()).relative_to(root)))
print('Linked paths',len(linked),'untracked',sorted(linked-tracked))
print('Untracked top-level files',sorted(str(p) for p in src.iterdir() if p.is_file() and p.name!='REVIEW.md' and str(p) not in tracked))
failures=[]
with tempfile.TemporaryDirectory(dir='scratch') as temp:
    d=Path(temp)/src
    d.mkdir(parents=True)
    for p in src.iterdir():
        if str(p) in tracked: shutil.copy2(p,d)
    if (src/'scratch').exists(): shutil.copytree(src/'scratch',d/'scratch')
    for name in ('M13','M182'): (d.parent/name).symlink_to((root/'swarm'/name))
    for path in linked:
        # Let the documentation checker see nearby read-only references.
        p=Path(temp)/path
        if p.exists(): continue
        p.parent.mkdir(parents=True,exist_ok=True)
        p.symlink_to(root/path)
    refs={p.read_bytes():p.name for p in src.glob('*.txt')}
    for group in sys.argv[1:]:
        for cmd in globals()[group].splitlines():
            args=cmd.split()
            for i,x in enumerate(args):
                if x in ('example.json','annulus.json'): args[i]=str(d/x)
            out=d/args[args.index('--out')+1] if '--out' in args and '--summary' not in args else None
            if out: out.unlink(missing_ok=True)
            t=time.monotonic()
            r=sp.run([sys.executable,'-u',d/args[0],*args[1:]],stdout=sp.PIPE,stderr=sp.STDOUT)
            print(cmd,round(time.monotonic()-t,3),'s',end=' ')
            if r.returncode:
                print('FAILED',r.returncode,r.stdout.decode()[-600:].replace(str(root),'.'))
                failures.append(cmd)
                continue
            if out:
                err=list(diff(json.loads(out.read_text()),json.loads((src/out.name).read_text())))
                assert all(map(math.isfinite,err))
                print('max scaled diff',max(err),'in',len(err),'values')
            elif r.stdout in refs: print('identical',refs[r.stdout])
            else:
                lines=r.stdout.decode().splitlines()
                print('OK',len(lines),'lines',lines[-2:])
print('Failures',failures)
if failures: sys.exit(3)
