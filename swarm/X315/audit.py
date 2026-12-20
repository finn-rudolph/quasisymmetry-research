"""Static checks and dependency comparison with X315's starting point. Run from repo root."""
from pathlib import Path
import collections, csv, functools, graphlib, re, subprocess, sys
root = Path('lean-pressure')
sys.path.insert(0,str(root))
import check

base='9efd254ba52b2c006d6f014624e377066fcb2d0c'
rows,problems=check.read_register(root)
assert not problems, problems
files=set(check.project_files(root))
frozen={p:r['sha'] for p,r in rows.items() if r['state']=='frozen'}
assert all(check.sha256(root/p)==h for p,h in frozen.items())
assert not {p for p in files-rows.keys() if p.startswith(('QS/Defs/','QS/Statements/','QS/Data/'))}
for p,r in rows.items():
    if r['state']=='draft' and 'Transverse' in p and p.startswith('QS/Data/'):
        assert check.sha256(root/p)==r['sha'], p
print('frozen hashes, transverse data hashes and register coverage OK', len(frozen), 'frozen')
def git(*args):
    return subprocess.check_output(['git',*args],text=True)
oldfiles=set(git('ls-tree','-r','--name-only',base+':lean-pressure','QS').splitlines())|{'QS.lean'}
assert not (oldfiles-files), oldfiles-files
changed=(files-oldfiles)|{p.split('/',1)[1] for p in git('diff','--name-only',base,'--','lean-pressure/QS/').splitlines()}
assert not changed.intersection(frozen)
assert all(Path(p).name.startswith('Transverse') for p in changed)
errors=check.forbidden(root,sorted(changed))
assert not errors,errors[:10]
print(len(changed),'edited / new modules, no forbidden hits')
def imports(src):
    return {m for _,m in check.imports_of(check.strip_lean(src)) if m.startswith('QS.')}
def deps(p):
    # All imports in these sources precede the module docs.
    with (root/p).open() as f:
        lines=[]
        for line in f:
            if line.startswith('/-!'):break
            lines.append(line)
            if len(lines)>200 and not ('/-' in line):break
    return imports(''.join(lines))
after={check.module_of(p):deps(p) for p in files}
before=dict(after)
for p in changed:
    m=check.module_of(p)
    if p not in oldfiles: del before[m]
    else: before[m]=imports(git('show',base+':lean-pressure/'+p))
weights={r['module']:r for r in csv.DictReader(
    (x for x in open('swarm/M273/modules.tsv') if not x.startswith('#')),delimiter='\t')}
touched={check.module_of(p) for p in changed}
def graph(g):
    affected=set(touched)&set(g)
    for m in graphlib.TopologicalSorter(g).static_order():
        if g[m].intersection(affected): affected.add(m)
    return affected
touchedall=graph(after)
graph(before)
print('possible rebuild',len(touchedall),'modules')
print('including tests',sorted(m for m in touchedall if m.startswith('QS.Tests.')))
print('previous CPU>300s or peak>20GiB or incomplete measurements (no predictions)')
for m in sorted(touchedall):
    if m not in weights:continue
    r=weights[m]
    if float(r['cpu_s'] or '0')>300 or float(r['peak_rss_gb'] or '0')>20 or r['meas_status']!='ok':
        print(m,r['meas_status'] or '-', r['cpu_s'] or '-',r['peak_rss_gb'] or '-',r['rec_max_s'] or '-')
late={'QS.Data.TransverseInv'+s for s in ('Low','Mid','Corrections','RawTangent','RawNormal','RawArea','RawR43','N')}|{'QS.Proofs.TransverseInvCorrect'}
early={'QS.Data.TransverseInvEquations','QS.Proofs.TransverseInvConditions'}
def users(g, root):
    return check.closure(g,['QS.Proofs.'+root])
for name in ['TransverseKernelRigidity','ParticularAlgebraicity','ParticularConics','QuarticRigidity',
             'CubicFirstExclusion','PressureP6Rigidity','DefiniteCircle','RankOneCircle','AngularRigidity','PressureRigidity']:
    orig=users(before,name)
    new=users(after,name)
    print(name,len(orig),'->',len(new),'removed',len(orig-new),'added',len(new-orig),
          'late',len(new&late),'early',len(new&early),'possibly affected',len(new&touchedall))
    assert late<=orig
    assert early<=new
    if name in ['TransverseKernelRigidity','RankOneCircle','AngularRigidity','PressureRigidity']:
        assert late<=new
    else:
        assert not late&new, late&new
    if name=='ParticularAlgebraicity':
        print('gone from 20',sorted(orig-new))
        print('added to 20',sorted(new-orig))
        assert not (orig-new)-late
assert len(users(before,'PressureRigidity'))==3991
