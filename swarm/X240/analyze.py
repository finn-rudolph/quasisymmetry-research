"""Verify the checked-in evidence. Use --collect [ref] to collect new ORCH output.
Run via swarm/sw run X240 from repository root, without any build or Lean process.
"""
import csv
from pathlib import Path
import hashlib,json,re,subprocess,sys

here=Path(__file__).resolve().parent
plans=json.loads((here/"sources.json").read_text())
quota={'33142747','33142749','33142751','33142753'}
gib=1024**2


def git(*args):
    return subprocess.check_output(["git",*args],text=True)


def batch_cpu():
    vals={}
    for path in sorted(here.glob("batch*.txt")):
        for r in csv.DictReader(path.read_text().splitlines(),delimiter='|'):
            k=r["JobID"].removesuffix(".batch")
            val=r["TotalCPU"]
            assert k.isdigit() and re.fullmatch(r"[0-9:.]+",val)
            if k in vals: assert vals[k]==val
            vals[k]=val
    return vals


def parse(path,txt):
    number,group=re.match(r'cluster_out.py copy of job (\d+) \(request X240/(\w+)\)',txt).groups()
    cols=re.search(r'^JobID\|.*$',txt,re.M)[0].split('|')
    def acct(key):
        line=re.search(r'^'+re.escape(number+key)+r'\|.*$',txt,re.M)
        if not line: return {}
        return {k:v for k,v in zip(cols,line[0].split('|')) if k in
            ('State','ExitCode','Elapsed','Start','End','Restarts','NodeList','AllocCPUS',
             'ReqMem','MaxRSS','TotalCPU','UserCPU','SystemCPU')}
    job=dict(number=number,group=group,path=path,sha=hashlib.sha256(txt.encode()).hexdigest(),
             acct=acct(''),batch=acct('.batch'),events=[])
    hosts=re.findall(r'^host (\S+) job (\d+) restart (\d+) start ',txt,re.M)
    if number!='33144395':
        assert hosts==[(job['acct']['NodeList'],number,job['acct']['Restarts'])]
    if group=='stack':
        assert '\nLean thread stack 524288 KiB\n' in txt
    inputs=re.findall(r'^Inputs (\w+) (\w+) driver (\w+) cache (\d+) mode (\w+)',txt,re.M)
    if inputs:
        lane,src,r,c,g=inputs[-1]
        assert g==group
        job.update(lane=lane,source=src,driver=r,cache=c)
    for name,wall,u,s,rss in re.findall(r'^(prebuild|experiment) wall=([\d.]+) user=([\d.]+) sys=([\d.]+) rss=(\d+)',txt,re.M):
        job[name]=dict(wall=float(wall),user=float(u),sys=float(s),rss=int(rss))
    for line in txt.splitlines():
        if not line.startswith('X240 {'): continue
        ev=json.loads(line[5:])
        if 'detail' in ev:
            ev['detail']=re.sub(r'[^ \t\n]*[/]Bench(\d+)\.lean',r'Bench\1.lean',ev['detail'])
        job['events'].append(ev)
    if number in quota: job['incident']='file quota during prebuild'
    if number=='33144395': job['incident']='preempted, pending restart cancelled'
    if number in batch_cpu():
        job['totalcpu']=batch_cpu()[number]
    return job


def verify(job):
    group=job['group']
    plan=plans[group]
    if 'source' in job:
        assert (job['driver'],job['source'],job['cache'])==(plan['driver'],plan['source'],'33126660')
    checks=plan['arms']
    runs={}
    setup=None
    finish=None
    for e in job['events']:
        t=e['event']
        if t=='setup':
            assert setup is None and e['group']==group and e['step']==job['number']
            if job['number']!='33144395': assert job['acct']['NodeList'].split('.')[0]==e['host'].split('.')[0]
            assert '611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9' in e['tool']
            setup=e
        elif t=='finish':
            finish=e
        elif t in ('module','sum'):
            assert setup
            k=e['case']
            spec=checks[k]
            a=runs.setdefault(k,dict(modules=[]))
            assert 'sum' not in a
            ms=a['modules']
            if t=='module':
                m=e['name']
                assert list(spec['modules'])[len(ms)]==m
                expected=spec['modules'][m]
                assert e['sha']==expected['sha'],(k,m,e['sha'],expected['sha'])
                assert e['checks']==expected['checks'] and e['roots']==len(expected['roots'])
                if e['status']=='ok':
                    assert e['rc']==0 and (not e['roots'] or e.get('audit'))
                assert not ms or ms[-1]['status']=='ok'
                ms.append(e)
            else:
                assert e['total']==len(spec['modules']) and e['j']==spec['j']
                assert e['n']==len(ms) and ms[-1]['status']==e['status']
                if e['status']=='ok': assert e['n']==e['total']
                assert abs(e['cpu']-sum(m['user']+m['sys'] for m in ms))<.002
                assert e['rss']==max(m['rss'] for m in ms)
                assert e['charge']==max(m['charge'] for m in ms)
                a['sum']=e
        else: assert t=='variants'
    if finish:
        assert bool(finish['incomplete'])==any(a['sum']['status']!='ok' for a in runs.values())
        if not finish['incomplete']: assert set(runs)==set(checks)
        assert all('sum' in a for a in runs.values())
        if job.get('experiment'):
            used=sum(a['sum']['cpu'] for a in runs.values())
            assert used < job['experiment']['user']+job['experiment']['sys']+1
            assert job['experiment']['rss'] >= max(a['sum']['rss'] for a in runs.values())
    return runs


def adjudicate(job,case,a):
    """Preserve raw flags. Reclassify only the exact known private-name false negative."""
    if not a.get('sum'): return 'interrupted'
    status=a['sum']['status']
    if job['number']=='33146956' and case=='row3-one-1-0':
        m,=a['modules']
        assert m['status']==status=='axioms' and m['rc']==0 and m['roots']==2
        expected=plans['repilot']['arms'][case]['modules']['Bench0']
        assert m['sha']==expected['sha']=='d259b3356b0b4a88127038fc4db03365cbe614ca9fac6c82d763df166d58d575'
        output=''.join(f"'_private.Bench0.0.{r}' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
                     for r in expected['roots'])
        assert m['detail']==output
        return 'ok (private)'
    if status=='recursion' and 'Stack overflow detected' in a['modules'][-1].get('detail',''):
        return 'stack overflow'
    if job['group']=='before' and case=='Bound-one-8-0':
        assert 'is false' in a['modules'][-1]['detail'] and status=='error'
        return 'unsupported derivative'
    return status


def collect(ref):
    jobs={}
    ref=git('rev-parse',ref).strip()
    for p in git("ls-tree","-r","--name-only",ref,"--","rounds/R24/cluster_out/").splitlines():
        if not re.search(r'/X240_\w+/\w+_\d+.txt$',p): continue
        job=parse(p,git('show',ref+':'+p))
        verify(job)
        jobs[job['number']]=job
    assert jobs
    jobs=dict(sorted(jobs.items()))
    text=json.dumps(jobs,ensure_ascii=False,separators=(',',':'))
    assert not re.search(r'/home/|/orcd/|@[A-Za-z]+\.',text)
    (here/'measured.json').write_text(text+'\n')


def mem(v): return '—' if v<=0 else f'{v/gib:.3f}'
def sec(v): return f'{v:.2f}'


def details(jobs):
    print('# X240 measured attempts\n')
    print('Times are seconds, sizes are GiB. See [method](method.md) for definitions and exclusions. '
          'Rows without a completed status are resource observations only. '
          'Job totals include setup, private prerequisite builds and all arms. '
          'The [records](measured.json) include the source log path and SHA-256 for each attempt.\n')
    print('Slurm elapsed and batch TotalCPU ([initial](batch16.txt), [final](batch16b.txt)) '
          'are hh:mm:ss or mm:ss.sss. Prebuild and experiment are separate GNU time records. '
          'MaxRSS is the Slurm batch step. Each restart row covers the last attempt only. '
          'Job 33144395 shows the cancelled restart in accounting. Its log is from the prior preemption. '
          'A failed job can include completed comparisons and an incomplete arm. '
          'The private cubic audit is [checked explicitly](analyze.py) against both printed names and their full lists of axioms.\n')
    print('| Job | Mode | Node | Restarts | Cores | GiB requested | Status | Elapsed | TotalCPU | Batch MaxRSS | Prebuild wall / CPU | Experiment wall / CPU |')
    print('|---|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|')
    for i,j in jobs.items():
        a=j['acct']
        def stage(k):
            d=j.get(k)
            return '—' if not d else sec(d['wall'])+' / '+sec(d['user']+d['sys'])
        rss=j['batch'].get('MaxRSS','')
        if rss.endswith('K'): rss=mem(int(rss[:-1]))
        print('|',i,'|',j['group'],'|',a['NodeList'],'|',a['Restarts'],'|',a['AllocCPUS'],'|',a['ReqMem'].removesuffix('G'),'|',j.get('incident',a['State']),'|',
              a['Elapsed'],'|',j.get('totalcpu',a.get('TotalCPU') or '—'),'|',rss or '—','|',stage('prebuild'),'|',stage('experiment'),'|')
    for i,j in jobs.items():
        runs=verify(j)
        if not runs: continue
        setup=next(v for v in j['events'] if v['event']=='setup')
        print(f'\n## {j["group"]} · {i}\n')
        if j['group']=='stack':
            print('Both arms used `-s524288` (512 MiB Lean thread stack) instead of `-s65536`.\n')
        print(f'{setup["cpu"]} on {setup["host"]}, {len(setup["allowed"])} logical CPUs allowed. '
              f'Lake prebuild with {setup["threads"]} threads. '
              + ('Cgroup charge unavailable.\n' if setup["maxKiB"]<0 else
                 f'Job limit {mem(setup["maxKiB"])} GiB.\n'))
        print('| Arm | j | Processes | Status | Wall | CPU | Largest RSS |')
        print('|---|---:|---:|---|---:|---:|---:|')
        for k,a in runs.items():
            if 'sum' not in a:
                print('|',k,'| — |',len(a['modules']),'| interrupted | — | — | — |')
                continue
            s=a['sum']
            print('|',k,'|',s['j'],'|',str(s['n'])+'/'+str(s['total']),'|',adjudicate(j,k,a),'|',
                  sec(s['wall']),'|',sec(s['cpu']),'|',mem(s['rss']),'|')


if __name__=='__main__':
    if sys.argv[1:2]==['--collect']:
        collect(sys.argv[2] if len(sys.argv)>2 else 'swarm')
    jobs=json.loads((here/'measured.json').read_text())
    for i,cpu in batch_cpu().items():
        assert jobs[i]['totalcpu']==cpu
    details(jobs)
