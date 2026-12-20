"""Audit X313 evidence and import cuts without loading price.py."""
from fractions import Fraction as F
from decimal import Decimal as D
from pathlib import Path
import csv, subprocess, re, sys, traceback

def check():
    base=Path('swarm/X313')
    tracked=set(subprocess.check_output(['git','ls-files','-z']).decode().split('\0'))
    # Include the brief, docs, files named directly and graph entries.
    targets=set()
    for path in [*base.glob('*.*'),*base.glob('brief/*.*'),*base.glob('statements/*.*')]:
        if path.name=='REVIEW.md':continue
        targets.add(str(path))
        if path.suffix=='.md':
            doc=path.read_text()
            for s in re.findall(r'\]\(([^)]+)\)',doc):
                loc=s.split('#')[0]
                if loc: targets.add(str((path.parent/loc).resolve().relative_to(Path.cwd())))
            for key in re.findall(r'\b[a-f0-9]{8}\b',doc):
                if re.search('[a-f]',key):targets.add(f'knowledge/graph/{key}.md')
    for s in ('swarm/X312/regular.txt','swarm/X312/jacobi.txt','swarm/X312/eliminate.py',
              'swarm/M273/REVIEW.md','rounds/R24/cluster_out/X273_symbolic/symbolic_33403879.txt',
              'rounds/R24/cluster_out/X273_parameter/parameter_33424951.txt',
              'knowledge/graph/fc0f10e6.md','swarm/M273/modules.tsv'):
        targets.add(s)
    print('original sources and evidence',len(targets),'untracked',sorted(targets-tracked))
    assert targets<=tracked
    # Compare exact profile values, ordinary minus bounded.
    for rho in [F(1),F(1,2),F(3,4)]:
        x=F(1,2)-rho
        c=rho**2-4*rho/3+F(1,2)
        d=12*x+7
        g=-(x+F(1,2))/3
        diff=[-d*d/120-d/10+F(13,40)-c,(324*x*x+234*x+79)/162-c,
              (4078668*x*x-6817602*x+7244253)/2039334-c,
              (173712*x*x-1834833*x+10436082)/86856-c]
        spin=(58*g*g+8*g+1)/6-c
        print('rho',rho,'Delta,C',x,c,'ordinary',*diff,'spin g,difference',g,spin)
        assert all(diff) and (not g or spin)
    # Parse Lean imports from headers and find modules surviving via a user.
    with open('swarm/M273/modules.tsv') as f:
        rows={t['module']:t for t in csv.DictReader((l for l in f if not l.startswith('#')),delimiter='\t')}
    deps={}
    for name in rows:
        path='lean-pressure/'+name.replace('.','/')+'.lean'
        assert path in tracked
        uses=set()
        with open(path) as src:
            depth=0
            for line in src:
                # The import headers contain no strings apart from comments.
                buf=''
                for tok in re.split(r'(/-|-\/|--)',line):
                    if tok=='/-':depth+=1
                    elif tok=='-/' and depth:depth-=1
                    elif tok=='--' and depth==0:break
                    elif depth==0:buf+=tok
                words=buf.split()
                if not words or words[0] in ('module','prelude'):continue
                if 'import' not in words:break
                uses.update(w for w in words[words.index('import')+1:] if w.startswith('QS.'))
        assert uses<=rows.keys()
        deps[name]=uses
    report=(base/'price.txt').read_text()
    cut={tuple(line.split(' -> ')) for line in report.splitlines() if ' -> ' in line}
    assert len(cut)==11 and all(t in deps[n] for n,t in cut)
    listed={line.split()[-1] for line in report.splitlines() if re.match(r'^\s*\d+\.\d +\d+\.\d +\d+\.\d +[.ET-] +QS\.',line)}
    def imported(root):
        top='QS.Proofs.'+root
        seen={top}
        while True:
            bigger=seen.union(*(deps[n] for n in seen))
            if bigger==seen:return seen
            seen=bigger
    def orphaned(mods,root,extra=(),removed=cut):
        live=mods.copy()
        while True:
            new={'QS.Proofs.'+root,*extra}
            for parent in live:
                new.update(c for c in deps[parent] if (parent,c) not in removed)
            if live==new:return mods-live
            live=new
    def stats(subset):
        a=b=c=D(0)
        incomplete=[]
        for name in sorted(subset):
            r=rows[name]
            obs=D(r['elapsed_s'] or '0')
            old=D(r['rec_max_s'] or '0')
            b+=obs or old
            if r['meas_status']=='ok':
                a+=obs
                c+=D(r['own_s'])
            else:
                incomplete.append(name)
                a+=max(obs,old)
                c+=max(obs,old)
        print(len(subset),'elapsed, brief, own',a,b,c,'incomplete',len(incomplete))
    for root in ('DefiniteCircle','PressureRigidity'):
        before=imported(root)
        drop=orphaned(before,root)
        print(root,len(before),'before,',len(before-drop),'after')
        assert drop==listed and len(drop)==101
        assert 'QS.Proofs.ClockProfileSteps' in before-drop
        stats(drop)
        if root=='DefiniteCircle':
            assert len(before)==2776
            print('completed only')
            stats({n for n in drop if rows[n]['meas_status']=='ok'})
            for title,extra in [('restore Q4',['QS.Proofs.ClockDiskInputQ4']),
                                ('restore Q4 and moving',['QS.Proofs.ClockDiskInputQ4','QS.Proofs.QuarticRigidityMoving'])]:
                print(title)
                stats(orphaned(before,root,extra))
            spin=cut|{('QS.Proofs.ClockCurveExclusionSpin','QS.Lib.ClockSpin'+x) for x in ('Common','Estimates')}
            print('additional spin')
            stats(orphaned(before,root,removed=spin)-drop)
    print('PASS source tracking, profile comparisons and static cut.')
if __name__=='__main__':
    try:
        if not __debug__: raise RuntimeError('Assertions required')
        check()
    except Exception:
        traceback.print_exc()
        sys.exit(3)
