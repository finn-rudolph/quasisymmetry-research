"""Linux, single allocation. Run from lean-pressure with lake env python3.
Each measured module has a new name in a fresh directory and emits an olean.
"""
import hashlib, json, os, re, resource, signal, subprocess, time
from pathlib import Path

clock = time.monotonic
cg = Path('/sys/fs/cgroup')
for line in Path('/proc/self/cgroup').read_text().splitlines():
    if line.startswith('0::'):
        cg /= line[3:].lstrip('/')
for parent in (cg, *cg.parents):
    if re.fullmatch(r'job[_-]?\d+', parent.name):
        cg = parent
        break


def read(p, default=''):
    try:
        return p.read_text()
    except OSError:
        return default


def kbytes(name):
    s = read(cg/name).strip()
    return int(s)//1024 if s.isnumeric() else -1


def events():
    return dict(x.split() for x in read(cg/'memory.events').splitlines())


def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()


def emit(event, **args):
    print('X240', json.dumps(dict(event=event, **args), ensure_ascii=False,
                              separators=(',', ':')), flush=True)


def probe():
    return dict(cpu=next((l.split(':')[-1].strip() for l in
                          read(Path('/proc/cpuinfo')).splitlines()
                          if 'model name' in l), '?'),
                allowed=sorted(os.sched_getaffinity(0)), cgroup=cg.name,
                maxKiB=kbytes('memory.max'), step=os.getenv('SLURM_JOB_ID','local'),
                tool=subprocess.check_output(['lean','--version'],text=True).strip(),
                host=os.uname().nodename)


def module(d, name, body, roots, threads, timeout, ceiling):
    """One foreground process. Linux wait4 provides exact per-process accounting.
    Sample total cgroup charge including file cache at 100 ms intervals.
    """
    path=d/(name+'.lean')
    path.write_text(body)
    log=path.with_suffix('.log')
    cmd=['lean','-DautoImplicit=false','-DrelaxedAutoImplicit=false',
         '-DmaxHeartbeats=32000000', ('-s524288' if os.getenv("X_STACK_RETRY")=="1" else '-s65536'), f'-j{threads}', '-R',str(d),
         '-o',str(path.with_suffix('.olean')),str(path)]
    env=dict(os.environ, LEAN_NUM_THREADS=str(threads),
             LEAN_PATH=str(d.resolve())+os.pathsep+os.environ['LEAN_PATH'])
    ev=events()
    peak=kbytes('memory.current')
    start=clock()
    stop=''
    with log.open('wb') as f:
        p=subprocess.Popen(cmd,env=env,stdout=f,stderr=f)
        while True:
            pid,status,u=os.wait4(p.pid,os.WNOHANG)
            if pid:
                p.returncode=os.waitstatus_to_exitcode(status)
                break
            peak=max(peak,kbytes('memory.current'))
            if not stop:
                if clock()-start > timeout:
                    stop='wall-limit'
                elif ceiling and peak>ceiling:
                    stop='memory-guard'
                if stop:
                    p.send_signal(signal.SIGKILL)
            time.sleep(.1)
    elapsed=clock()-start
    txt=read(log)
    if not stop and p.returncode:
        if int(events().get('oom_kill',0))>int(ev.get('oom_kill',0)):
            stop='oom'
        elif 'deterministic timeout' in txt:
            stop='heartbeats'
        elif 'deep recursion' in txt or 'stack overflow' in txt.lower():
            stop='recursion'
        else:
            stop='error'
    if not stop:
        for r in roots:
            if not re.search(r"'"+re.escape(r)+r"' (?:depends on axioms: \[(?:(?:propext|Classical.choice|Quot.sound)(?:, )?)*\]|does not depend on any axioms)",' '.join(txt.split())):
                stop='axioms'
        if 'sorryAx' in txt or "uses 'sorry'" in txt or not path.with_suffix('.olean').exists():
            stop='audit'
    ret=dict(name=name,rc=p.returncode,status=stop or 'ok',wall=round(elapsed,3),
             user=round(u.ru_utime,3),sys=round(u.ru_stime,3),rss=u.ru_maxrss,
             charge=peak,lifetime=kbytes('memory.peak'),sha=sha(body),
             checks=body.count('decide +kernel'),roots=len(roots))
    if roots and not stop:
        ret["audit"]=sha("\n".join(re.findall(r"'[\w.]+' (?:depends on axioms: \[[^\]]+\]|does not depend on any axioms)", " ".join(txt.split()))))
    if stop:
        k=txt.find('error:')
        ret.update(detail=txt[max(0,k-80):max(0,k)+450] or txt[-450:])
    return ret


imp_re=re.compile(r'^(?:public |meta |public meta )?import +([.\w]+) *$', re.M)
def imports(body):
    return imp_re.findall(body)


def bench(base, label, specs, roots, threads=1, timeout=900, ceiling=0):
    """specs maps simple module names to code. Earlier keys can be imported.
    roots maps module names to fully qualified declarations to audit.
    """
    d=base/label
    d.mkdir()
    expected=set(roots)
    assert expected <= set(specs)
    runs=[]
    start=clock()
    cpu=time.process_time()
    for name,body in specs.items():
        assert body.startswith('module\n') and not re.search(r'\b(?:sorry|admit|native_decide)\b',body)
        rs=roots.get(name,[])
        body+=''.join('\n#print axioms '+r+'\n' for r in rs)
        row=module(d,name,body,rs,threads,timeout,ceiling)
        emit('module',case=label,**row)
        runs.append(row)
        if row['status']!='ok':
            break
    ok=runs[-1]['status']=='ok'
    emit('sum',case=label,j=threads,status=runs[-1]['status'],
         n=len(runs),total=len(specs),wall=round(clock()-start,3),
         cpu=round(sum(r['user']+r['sys'] for r in runs),3),
         monitor=round(time.process_time()-cpu,3),
         rss=max(r['rss'] for r in runs),charge=max(r['charge'] for r in runs),
         lifetime=kbytes('memory.peak'))
    return ok
