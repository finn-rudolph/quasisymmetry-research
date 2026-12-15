"""Independent checks of the retained phase, RSS and read accounting."""
import csv
import datetime as dt
import os
from pathlib import Path
import re

here = Path(__file__).resolve().parent
scratch = Path('lean-pressure/scratch/X230')
birth, mtime = {}, {}
for row in (here/'original-times.txt').read_text().splitlines():
    path, b, m = row.split('  ')
    birth[Path(path).name] = dt.datetime.fromisoformat(b).timestamp()
    mtime[Path(path).name] = dt.datetime.fromisoformat(m).timestamp()
print('stock wall from stamps, waiting/startup, generated script to output',
      mtime['stock.time']-birth['stock.time'], birth['check']-birth['stock.time'], mtime['axioms.out']-mtime['Axioms.lean'])
print('profile wall from stamps, launch to output', mtime['profile.time']-birth['profile.time'], mtime['profile.out']-birth['profile.time'])
print('GNU time records')
for file in ('stock.time','profile.time'):
    print(file,(scratch/file).read_text().splitlines()[1])

with (scratch/'profile.csv').open() as f:
    samples = [{k:float(v) for k,v in r.items() if k != 'kind'} for r in csv.DictReader(f) if r['kind']=='audit']
ticks = os.sysconf('SC_CLK_TCK')
shift = [r['sec']-r['mono'] for r in samples]
assert max(shift)-min(shift)<.01
marks, calls, mod, roots, pair = {}, [], {}, {}, {}
with (scratch/'profile.detail').open() as f:
    for row in f:
        k,*v = row.rstrip('\n').split('\t')
        if k=='MARK':
            name, ns, stat = v
            proc = stat.split()
            assert int(proc[0]) == samples[0]['pid'] and int(proc[21])/ticks == samples[0]['start']
            io = [int(next(f).split()[1]) for _ in range(6)]
            marks[name] = [int(ns)/1e9, (int(proc[13])+int(proc[14]))/ticks, io[0]/2**20, int(proc[11]), *io[1:]]
        elif k=='AXNS':
            calls.append(int(v[0]))
        elif k=='MODULE':
            assert v[0] not in mod
            mod[v[0]] = int(v[1]),int(v[2])
        elif k=='ROOT':
            roots[v[0]] = int(v[1])
        elif k=='PAIR':
            pair[v[0]] = (int(v[1]),int(v[2]))
        else:
            raise ValueError(k)
by_name = [ln.split('\t')[1:3] for ln in (scratch/'profile.out').open() if ln.startswith('AX\t')]
assert len(calls)==len(by_name)
idx = 0
for m,(count,t) in mod.items():
    assert all(n==m for n,_ in by_name[idx:idx+count])
    assert sum(calls[idx:idx+count])==t
    idx += count
assert idx==len(calls) and not mod['QS'][0]
assert list(mod) == re.findall('^import (QS.*)$',(scratch/'profile.lean').read_text(),re.M)
print('modules, axiom calls, summed seconds, private seconds',len(mod),len(calls),sum(calls)/1e9,
      sum(t for (_,n),t in zip(by_name,calls) if n.startswith('_private.'))/1e9)
print('roots, summed function seconds',len(roots),sum(roots.values())/1e9)

marks['launch'] = [samples[0]['start']-shift[0],0,0,0]
def delta(x,y):
    return tuple(b-a for a,b in zip(marks[x][:4],marks[y][:4]))


def total(prefix,following,names):
    return tuple(map(sum, zip(*(delta(prefix+n,following+n) for n in names))))


print('wall s, CPU s, process reads MiB, major faults')
for name,l,r in [('startup','launch','start'), ('through output','launch','end'), ('write','write','end')]:
    print(name,*delta(l,r))
print('proof walks',*total('before ','after ',roots))
for root,(a,b) in pair.items():
    print(root,a/1e9,b/1e9)
print('references',*total('ref ','hit ',pair))
print('cache hits',*total('hit ','done ',pair))
early = [r for r in samples if r['mono'] <= marks['end'][0]]
print('sample count, worst spacing s',len(early),max(b['mono']-a['mono'] for a,b in zip(early,early[1:])))
peak = max(early,key=lambda r:r['VmRSS'])
print('HWM KiB at first marker, at end, max sampled',marks['start'][5], marks['end'][5],max(x['VmHWM'] for x in early))
print('largest sampled RSS, associated anon and file KiB',peak['VmRSS'],peak['RssAnon'],peak['RssFile'])
print('largest sampled anon KiB and cgroup GiB',max(x['RssAnon'] for x in early),max(x['cgbytes'] for x in early)/2**30)
for a,b in (('launch','start'),('start','end')):
    left,right = (min(samples,key=lambda r:abs(r['mono']-marks[k][0])) for k in (a,b))
    print(a,b,'cgroup file refaults and I/O PSI some seconds',right['refault']-left['refault'],(right['io']-left['io'])/1e6)

# Independent second pair. Stock includes 'lake env'. The candidate starts inside 'lake env'.
stock_bounds = [dt.datetime.fromisoformat(line.split('  ')[-1]).timestamp()
                for line in (here/'stock-times.txt').read_text().splitlines()]
candidate_log = (here/'candidate.txt').read_text()
candidate_bounds = list(map(float, re.search('return epochs (.+)', candidate_log).group(1).split()[:2]))
print('review audit window, seconds. Approximate whole-scope counters from nearest samples')
for label,(start,stop) in (('stock',stock_bounds),('candidate',candidate_bounds)):
    samples = [list(map(float,line.split())) for line in (here/f'{label}-scope.txt').read_text().splitlines()[1:]]
    i,j = (min(range(len(samples)),key=lambda k:abs(samples[k][0]-t)) for t in (start,stop))
    assert samples[0][0] <= start < stop <= samples[-1][0]
    block = samples[i:j+1]
    stamp,cpu,current,anon,file,major,refault,psi = zip(*block)
    print(label,'wall s',stop-start,'sample bounds',stamp[0],stamp[-1],'worst gap',max(b-a for a,b in zip(stamp,stamp[1:])))
    print('CPU s, max current GiB, max anon MiB, max file GiB', (cpu[-1]-cpu[0])/1e6,max(current)/2**30,max(anon)/2**20,max(file)/2**30)
    print('major faults, file refaults, PSI io some s',major[-1]-major[0],refault[-1]-refault[0],(psi[-1]-psi[0])/1e6)
print('reduction in this pair (%)',100*(1-(candidate_bounds[1]-candidate_bounds[0])/(stock_bounds[1]-stock_bounds[0])))
