"""Price proposed import cuts against M273, keeping every unsplit module.
Run with SW_MEM_GB=2 swarm/sw run X313 swarm/X313/price.py > swarm/X313/price.txt
"""
from pathlib import Path
import csv
import re
import sys
import traceback
from collections import defaultdict

root=Path(__file__).resolve().parents[2]
with (root/'swarm/M273/modules.tsv').open() as f:
    rows={r['module']:r for r in csv.DictReader((l for l in f if not l.startswith('#')),delimiter='\t')}

def cost(r):
    t=float(r['elapsed_s'] or 0)
    return t if r['meas_status']=='ok' else max(t,float(r['rec_max_s'] or 0))

def own(r):
    return float(r['own_s']) if r['meas_status']=='ok' and r['own_s'] else cost(r)

def proxy(r):
    return float(r['elapsed_s'] or r['rec_max_s'] or 0)

def home(r):
    return {int(h.strip().split()[0]) for h in r['home'].split('+') if h.strip()}

def group(names):
    ns=sorted(names)
    rs=[rows[n] for n in ns]
    def total(f):
        return sum(f(r) for r in rs)
    return (f"{len(ns):4d} modules  elapsed {total(cost):9.1f}  own {total(own):9.1f}"
            f"  brief {total(proxy):9.1f}  incomplete {total(lambda r:r['meas_status']!='ok')}")

edges={}
def read(n):
    if n not in edges:
        assert n in rows,n
        path=(root/'lean-pressure'/n.replace('.','/')).with_suffix('.lean')
        with path.open() as f:
            edges[n]={m.group(1) for l in f if (m:=re.match(r'^(?:(?:public|meta|private) )*import (QS\.[.\w]+)',l))}
    return edges[n]

def skip(n,m):
    if n=='QS.Proofs.QuarticRigidity':
        return m.endswith('QuarticRigidityMoving')
    if n=='QS.Proofs.ClockCurveExclusionFilters':
        return 'ClockHarmonic' in m or 'ClockDiskInputFive' in m
    if n=='QS.Lib.ClockEndBalanceBounded':
        return 'ClockBounded' in m or 'ClockDiskInputFive' in m
    return False

def closure(seeds,cut=False,omit_spin=False):
    seen=set()
    todo=list(seeds)
    while todo:
        n=todo.pop()
        if n in seen:
            continue
        seen.add(n)
        todo.extend(m for m in read(n) if (not cut or not skip(n,m)) and not
                    (omit_spin and n=='QS.Proofs.ClockCurveExclusionSpin' and
                     (m.endswith('ClockSpinCommon') or m.endswith('ClockSpinEstimates'))))
    return seen

def main():
    before=closure(['QS.Proofs.DefiniteCircle'])
    after=closure(['QS.Proofs.DefiniteCircle','QS.Proofs.QuarticRigidityConstant'],True)
    drop=before-after
    print('30 imports before',group(before))
    print('30 imports kept',group(after))
    print('removed',group(drop))
    assert len(before)==2776 and after<=before
    by=defaultdict(set)
    for n in drop:
        assert home(rows[n]) in ({23},{25}),n
        key='23 conic' if home(rows[n])=={23} else (
            '25 harmonic' if 'ClockHarmonic' in n else '25 bounded' if 'ClockBounded' in n else '25 input')
        by[key].add(n)
    print('Incomplete flag T timeout, E error, - unmeasured, . ok. Seconds from M273.')
    for key in sorted(by):
        print(key,group(by[key]))
        print(' elapsed    own     brief  flag module')
        for n in sorted(by[key],key=lambda n:(-cost(rows[n]),n)):
            r=rows[n]
            mark={'timeout':'T','error':'E','':'-','ok':'.'}[r['meas_status']]
            print(f"{cost(r):7.1f}  {own(r):7.1f}  {proxy(r):7.1f}  {mark}   {n}")
    print('by home (shared modules included in each, before cut)')
    for j in range(19,31):
        print(j,group(n for n in before if j in home(rows[n])))
    print('union 20-30',group(n for n in before if home(rows[n])&set(range(20,31))))
    print('retained 23 after cut',group(n for n in after if 23 in home(rows[n])))
    print('retained check')
    for n in sorted(after):
        if ('ClockDiskInput' in n or 'ClockHarmonic' in n or 'ClockBounded' in n or
            'ClockProfile' in n or 'QuarticRigidity' in n) and cost(rows[n])>100:
            print(n,rows[n]['meas_status'],cost(rows[n]))
    top=closure(['QS.Proofs.PressureRigidity'],True)
    print('30 drops still imported into 44',sorted(drop&top))
    print('possible extra if replacing just two NoEarly spin imports (not credited)')
    diff=after-closure(['QS.Proofs.DefiniteCircle'],True,True)
    print(group(diff))
    print(' '.join(sorted(diff)))
    print('sensitivity and break-even budgets for old imports only')
    print('completed measurements alone',group(n for n in drop if rows[n]['meas_status']=='ok'))
    print('25 only',group(n for n in drop if home(rows[n])=={25}))
    q=closure(['QS.Proofs.ClockDiskInputQ4'],True)-after
    print('charge back Q4 proof and dependencies',group(q))
    print('all except Q4',group(drop-q))
    print('25 only, except Q4',group(n for n in drop-q if home(rows[n])=={25}))
    print('direct cut edges')
    for n in sorted(before):
        for m in sorted(read(n)):
            if skip(n,m):
                print(n,'->',m)
    print('PASS. Static import comparison only.')

if __name__=='__main__':
    try:
        if not __debug__:
            raise RuntimeError('Assertions required')
        main()
    except Exception:
        traceback.print_exc()
        sys.exit(3)

