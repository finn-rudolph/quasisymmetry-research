"""Tabulate completed bench, families or weights JSON files, checking inputs and matching."""
from hashlib import sha256
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent/'cluster'))
import bench
from families import family_cases
import weights


def summarize(path, family, rehearsal=False, weight_rev=None):
    base = Path('lean-pressure')
    if weight_rev:
        tasks = weights.cases(weights.base,weight_rev,True)[0]
    else:
        tasks = (family_cases(base,True)[0] if family else dict(bench.cases(base,True)))
    items = {}
    if rehearsal:
        print('Parser rehearsal only')
    for key, (src, body) in tasks.items():
        rec = json.loads((path/(key+'.json')).read_text())
        assert rec['name']==key and rec['path']==src
        assert rec['sha256']==sha256(body.encode()).hexdigest(),key
        assert rec['small']==rehearsal and rec['ok'] and rec['rc']==0,key
        if not rehearsal:
            assert len(rec['cpus'])==4 and 'import' in rec['profile'], key
        items[key]=rec
    print('case job wall_s user_s sys_s CPU_s peak_GiB import_s wall_minus_import_s typeclass_s checking_s')
    def cpu(m):
        return m['user']+m['sys']
    def own(m):
        return m['wall']-m['profile']['import']
    def show(t):
        return f'{t:.4f}' if t is not None else 'absent'
    for k,m in items.items():
        p=m['profile']
        print(k,m['job'],m['wall'],m['user'],m['sys'],show(cpu(m)),show(m['rss_KiB']/2**20),
              show(p.get('import')),show(own(m)),show(p.get('typeclass inference')),show(p.get('type checking')))
    if rehearsal: return
    print('case same_host_and_cpus wall_ratio CPU_ratio peak_ratio wall_minus_import_ratio (orig / typed)')
    for k,m in items.items():
        if not k.endswith('-orig'):continue
        name=k[:-5]
        n=items[name+'-typed']
        print(name,m['host']==n['host'] and m['cpus']==n['cpus'],show(m['wall']/n['wall']),
              show(cpu(m)/cpu(n)),show(m['rss_KiB']/n['rss_KiB']),show(own(m)/own(n)) if own(n)>0 else '-')
    if not family and not weight_rev:
        for i in ['orig','typed']:
            w,d=[items[n+'-'+i] for n in ('whole','defs')]
            print('definitions / whole',i,'CPU',show(cpu(d)/cpu(w)),'typeclass',
                  show(d['profile']['typeclass inference']/w['profile']['typeclass inference']))
    print('case sha256')
    for k,m in items.items(): print(k,m['sha256'])


if __name__ == '__main__':
    rev=sys.argv[sys.argv.index('--weights')+1] if '--weights' in sys.argv else None
    summarize(Path(sys.argv[1]), '--families' in sys.argv,'--rehearsal' in sys.argv,rev)
