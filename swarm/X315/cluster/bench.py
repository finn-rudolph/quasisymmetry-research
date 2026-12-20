"""Matched elaboration measurements on the 33707756 cache (read only).
Invoke via bench.sh. See README.md. One private directory per variant.
"""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import json
import os
import re
import subprocess
import sys
import tempfile

baseline = {
    'RawTangent': '8aad6190278268fbbb392b00c19538fda59a901aede927bd8f2fa1fde2a29ba7',
    'Mid': 'd0128e052ce51f823690acaf740063d52fc3c9a922ce65283eb864136312cdd3',
}


def cases(cache, small):
    # This pilot starts from the checked sources. Production changes instead
    # print these types directly from the monomials in reduce.py.
    for name in baseline:
        path = 'QS/Data/TransverseInv' + name + '.lean'
        src = ((cache/path).read_text() if not small else
               subprocess.check_output(['git', 'show', '9efd254:lean-pressure/'+path], text=True))
        assert sha256(src.encode()).hexdigest() == baseline[name]
        if name == 'RawTangent':
            defs, n = re.subn(r'^set_option maxRecDepth 8192 in\n.*?^\n', '', src,
                              flags=re.M | re.S)
            assert n == 5 and 'theorem ' not in defs and defs.count('def Jet.') == 10
            first = defs[:defs.index('def Jet.coW40')] + defs[defs.rindex('\nend\n')+1:]
            assert first.count('def Jet.') == 1
            targets = {'whole':src, 'defs':defs, 'vW40':first}
        else:
            targets = {'mid':src}
        for target, original in targets.items():
            exp = re.sub(r'\^ (\d+)',r'^ (\1 : ℕ)',original)
            typed = re.sub(r'\((-?\d+(?:/\d+)?)\)', r'(\1 : F)',exp)
            typed = re.sub(r'(?<![\w/^-])(\d+) \*',r'(\1 : F) *',typed)
            raw = re.sub(r'\((\d+) : (?:ℕ|F)\)',r'\1',typed).replace(' : F)',')')
            assert raw == original
            assert re.findall(r'^theorem .*?^\n',typed,re.M|re.S) == re.findall(
                r'^theorem .*?^\n',original,re.M|re.S)
            yield target+'-orig', (path, original)
            yield target+'-typed', (path, typed)
            if target == 'vW40':
                yield target+'-exp', (path, exp)
                yield 'header', (path, original.split('/-!')[0])


def profile(log):
    stats = {}
    tail = log.partition('cumulative profiling times:')[2]
    for key, t, unit in re.findall(r'^\t(.+?) ([\d.]+(?:[eE][+-]?\d+)?)(m?s)$',tail,re.M):
        stats[key] = float(t) / (1000 if unit=='ms' else 1)
    return stats


def cores():
    found = {}
    for c in sorted(os.sched_getaffinity(0)):
        top = Path(f'/sys/devices/system/cpu/cpu{c}/topology')
        k = tuple((top/s).read_text().strip() for s in ('physical_package_id','core_id'))
        found.setdefault(k,c)
    return list(found.values())


def run(cache, out, small, plan=None):
    if plan is None:
        tasks = dict(cases(cache, small))
        chunks = [['whole-orig', 'whole-typed'], ['defs-orig', 'defs-typed'],
                  ['mid-orig', 'mid-typed'], ['vW40-orig', 'vW40-typed', 'vW40-exp']]
    else:
        tasks,chunks = plan
    assert len(chunks)==4 and sorted(sum(chunks,[])+['header'])==sorted(tasks)
    if small:
        print('Local rehearsal only. No cluster measurements.')
        chunks = [list(tasks)]
        slots = [list(os.sched_getaffinity(0))[:1]]
    else:
        cpu = cores()
        assert len(cpu) >= 16
        slots = [cpu[i:i+4] for i in range(0,16,4)]
        print(subprocess.check_output(['lean','--version'],cwd=cache,text=True).strip())
    paths = [cache/'.lake/build/lib/lean']
    paths.extend(sorted(cache.glob('.lake/packages/*/.lake/build/lib/lean')))
    out.mkdir(parents=True, exist_ok=True)

    def one(name, slot):
        path, text = tasks[name]
        digest = sha256(text.encode()).hexdigest()
        result = out/(name+'.json')
        if result.exists():
            rec = json.loads(result.read_text())
            assert rec['sha256'] == digest
            if rec['ok']:
                print('reused', name)
                return True
        with tempfile.TemporaryDirectory(dir=out) as tmp:
            root = Path(tmp)
            (root/path).parent.mkdir(parents=True)
            (root/path).write_text(text)
            (root/'lean-toolchain').write_bytes((cache/'lean-toolchain').read_bytes())
            cmd = ['lean','--profile','-Dprofiler.threshold=2000',
                   '-DautoImplicit=false','-DrelaxedAutoImplicit=false',path,
                   '-o','mod.olean','-i','mod.ilean','-c','mod.c']
            if small:
                cmd = [sys.executable,'-c',
                       'print("cumulative profiling times:\\n\\timport 0.1s\\n\\ttypeclass inference 1.1e+03ms")']
            argv = ['/usr/bin/time','-f','%e %U %S %M','-o','usage','taskset','-c',
                    ','.join(map(str,slot)), 'timeout','7200'] + cmd
            env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str,paths)),
                       LEAN_NUM_THREADS=str(len(slot)))
            with (out/(name+'.log')).open('w') as f:
                p = subprocess.run(argv,cwd=root,env=env,stdout=f,stderr=subprocess.STDOUT)
            log = (out/(name+'.log')).read_text(errors='replace')
            prof = profile(log)
            if small:
                assert prof.get('typeclass inference') == 1.1
            wall, user, system, rss = (root/'usage').read_text().splitlines()[-1].split()
            ok = p.returncode == 0 and bool(prof) and (small or (root/'mod.olean').is_file())
            rec = dict(ok=ok, rc=p.returncode, name=name, path=path, sha256=digest, cpus=slot,
                       host=os.uname().nodename.split('.')[0],job=os.getenv('SLURM_JOB_ID'),
                       wall=float(wall),user=float(user),sys=float(system),rss_KiB=int(rss),
                       profile=prof,small=small)
            result.with_suffix('.tmp').write_text(json.dumps(rec,indent=2,sort_keys=True)+'\n')
            result.with_suffix('.tmp').replace(result)
            print(name, digest, 'rc', p.returncode, 'wall user sys KiB', wall, user, system, rss,
                  'import',prof.get('import'),'tc',prof.get('typeclass inference'),
                  'kernel',prof.get('type checking'),flush=True)
            if not ok:
                print(log[-1600:], flush=True)
            return ok

    if not small and not one('header', slots[0]):
        sys.exit(3)
    def worker(chunk, slot):
        return [one(name,slot) for name in chunk]
    with ThreadPoolExecutor(max_workers=len(chunks)) as pool:
        results = list(pool.map(worker, chunks, slots))
    if not all(map(all, results)):
        sys.exit(3)
    assert all((out/(name+'.json')).is_file() for name in tasks)


if __name__ == '__main__':
    run(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), '--small' in sys.argv)
