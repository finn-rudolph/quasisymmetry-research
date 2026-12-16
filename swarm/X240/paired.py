"""One row per distinct matched group, no addition across overlapping tests."""
from collections import defaultdict
import json
from analyze import adjudicate,verify,here,plans,sec,mem


def family(g,t):
    if g in ('Half','Full','Bound'): return g+' ranges'
    if g=='half' and t=='transfer': return 'C52 transfer'
    if g=='before' or g=='clip': return t+' correction'
    if g=='columns': return t[:-4]+' columns'
    if g=='slices': return 'X227 Slice'
    if g=='algebra':
        return dict(high42='X190 eqR42',slow='X201 slow',regular='X201 regular',
                    early='X226 readN').get(t,'X204 raw')
    if g=='profiles': return 'X201 weights' if t.startswith('r') else 'X204 '+t
    if g in ('repilot','stack'): return dict(lead='Leading det',det='Full det',row3='C32 and Q3',row4='C43')[t]
    return None


def build(jobs):
    good=defaultdict(list)
    for i,job in jobs.items():
        g=job['group']
        runs=verify(job)
        if g=='pilot' or 'incident' in job: continue
        tests=defaultdict(dict)
        for k,r in runs.items():
            if k=='inputs' or '-imports-' in k: continue
            t,v,j,b=k.rsplit('-',3)
            if not family(g,t): continue
            if adjudicate(job,k,r).startswith('ok'):
                tests[t,j,b]['files' if v=='split' else v]=(k,r['sum'])
        for (t,j,b),vs in tests.items():
            if not {'one','files'}<=vs.keys(): continue
            name=family(g,t)
            if name in ('C52 transfer','Half ranges','Full ranges','Bound ranges'):
                assert 'joined' in vs
            target=set()
            for v,(k,r) in vs.items():
                root=plans[g]['arms'][k]['targets']
                target.add(tuple(sorted((n.replace('.M209Mono.','.').replace('_mono','_input'),h) for n,h in root.items())))
            assert len(target)==1,(i,t)
            good[i,name,int(j)].append((t,{k:s for k,(_,s) in vs.items()}))
    return good


def total(xs):
    return ' / '.join([sec(sum(x[k] for x in xs)) for k in ('wall','cpu')]+[mem(max(x['rss'] for x in xs))])


def show(good):
    print('# Complete comparisons\n')
    cases={(i,key,t) for (i,key,j),ps in good.items() for t,_ in ps}
    print(f'{len(cases)} distinct cases plus {sum(map(len,good.values()))-len(cases)} worker-count repeats. '
          'Direct checks the target without the intermediate checkpoints under study. '
          'Joined keeps those checkpoints in one process. Original uses the archived proofs at the '
          '[measured boundaries](method.md#what-the-paired-proofs-check). The two half-speed endpoints '
          'have no completed direct timing. See [the decision record](result.md) for their cutoffs.\n')
    print('Each timing cell gives **wall s / CPU s / peak process GiB**. Each row uses only completed '
          'arms from the same attempt. Within a row the times add across the indicated cases and peak RSS '
          'is the largest process. The count of faster direct checks compares wall times. '
          'Rows overlap. For example, the Full correction contains several ranges also measured in isolation. '
          'The X227 rows measure only the main Trim conclusions. Both C43 arms used `-s524288`. '
          'Use [timings](timings.md) for individual arms, import controls, interrupted runs and whole-job costs.\n')
    print('| Job | Family | j | Cases | Direct | Joined | Original | Direct faster |')
    print('|---|---|---:|---:|---:|---:|---:|---:|')
    order=['half','Bound','Full','Half','before','clip','columns','algebra','profiles','slices','repilot','stack']
    for (i,key,j),ps in sorted(good.items(),key=lambda item:order.index(jobs[item[0][0]]['group'])):
        rows=[vs for _,vs in ps]
        assert all(set(r)==set(rows[0]) for r in rows)
        def fmt(k):
            return total([v[k] for v in rows]) if k in rows[0] else '—'
        wins=sum(v['one']['wall']<v['files']['wall'] for v in rows)
        print('|',i,'|',key,'|',j,'|',len(rows),'|',fmt('one'),'|',fmt('joined'),'|',fmt('files'),'|',wins,'|')
    print('\n## Worker count\n')
    print('Only these cases were repeated with a different Lean worker count. '
          'The order reverses at eight workers, so cache warming and thread effects cannot be separated. '
          'These repeat measurements also appear above.\n')
    print('| Job | Case | Arm | j=1 | j=8 |')
    print('|---|---|---|---:|---:|')
    for (i,key,j),ps in good.items():
        if j==8 and (i,key,1) in good:
            singles=dict(good[i,key,1])
            for name,m in ps:
                for v in ('one','joined','files'):
                    print('|',i,'|',name,'|',v,'|',total([singles[name][v]]),'|',total([m[v]]),'|')


if __name__=="__main__":
    jobs=json.loads((here/'measured.json').read_text())
    show(build(jobs))
