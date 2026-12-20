"""Referee calculation for M273. Run from repository root with swarm/sw run M273.
Only the optional raw-data checks require scratch/M273/main. No imports from M273.
"""
from pathlib import Path
from subprocess import check_output
from collections import Counter, defaultdict
from statistics import median
from graphlib import TopologicalSorter
from hashlib import sha256
import csv, json, re

base = Path('swarm/M273')
raw = Path('scratch/M273/main')
lp = Path('lean-pressure')
def git(*args):
    return check_output(['git', *args]).decode().splitlines()
tracked = set(git('ls-files'))
def read(f):
    assert str(f) in tracked, f
    return Path(f).read_text()
def table(name, key):
    return {r[key]: r for r in csv.DictReader(read(base/name).splitlines()[1:], delimiter='\t')}
tab = table('modules.tsv','module')
comp = table('companions.tsv','num')
register = read('rounds/R24/formalization/companions.md')
roots = {int(i):'QS.Proofs.'+n for i,n in re.findall(r'\*\*(\d+) · `(\w+)`',register)}
assert len(roots)==44
roots[45]='QS.Proofs.Rigidity'
files = {p[14:-5].replace('/','.'):Path(p) for p in tracked
         if p.startswith('lean-pressure/QS') and p.endswith('.lean')}
assert set(files)==set(tab)
def tasks(part):
    return {m:(path,digest) for m,path,digest,_ in
            (l.split() for l in read(base/'cluster'/('tasks_'+part+'.txt')).splitlines()[1:])}
main,giants = tasks('main'),tasks('giants')
old = main | giants
tree = git('ls-tree','-r','--name-only','621db2e','lean-pressure/QS.lean','lean-pressure/QS')
assert set('lean-pressure/'+v[0] for v in old.values())=={s for s in tree if s.endswith('.lean')}
assert not git('diff','--name-only','--diff-filter=MD','621db2e','--','lean-pressure/QS.lean','lean-pressure/QS')
assert not git('diff','--name-only','5a74eef','--',str(base/'cluster'))
print('sources, main, giants, disjoint, extra',len(files),len(main),len(giants),not(main.keys()&giants.keys()),sorted(files.keys()-old.keys()))
for r in tab.values():
    if r['rec_file'].startswith('rounds/'):
        assert all(p in tracked for p in r['rec_file'].split(' or '))
# Read Lean headers only. Handle balanced nested block comments, stripping line comments too.
def header(f):
    depth=0
    with f.open() as src:
        for line in src:
            buf=''
            while line:
                if depth:
                    a,b = line.find('/-'),line.find('-/')
                    if a==b==-1: break
                    if a>=0 and (b<0 or a<b):
                        depth+=1
                        line=line[a+2:]
                    else:
                        depth-=1
                        line=line[b+2:]
                else:
                    line=line.split('--',1)[0]
                    pre,op,line=line.partition('/-')
                    buf+=pre
                    if op: depth+=1
            tok=buf.split()
            if not tok or tok[0] in ('module','prelude'): continue
            if 'import' not in tok: break
            i=tok.index('import')
            assert set(tok[:i]) <= {'public','meta','private'}
            yield from [v for v in tok[i+1:] if v!='all']
deps={}
for m,f in sorted(files.items()):
    if m in old:
        assert old[m]==(str(f.relative_to(lp)),sha256(f.read_bytes()).hexdigest())
    deps[m]={n for n in header(f) if n.startswith('QS.') or n=='QS'}
    assert deps[m] <= files.keys()
order = list(TopologicalSorter(deps).static_order())
# Keep a transitive set only at each proof root and witness.
def closure(m, graph=deps):
    reached = {m}
    for v in reversed(order if graph is deps else list(TopologicalSorter(graph).static_order())):
        if v in reached: reached.update(graph[v])
    return reached
cl = {i:closure(r) for i,r in roots.items()}
top=cl[44]
wits = {m.replace('QS.Statements.','QS.Proofs.'):None for m in files
        if m.startswith('QS.Statements.') and '_witness' in m}
wc={w:closure(w) for w in wits}
extra=set().union(*wc.values())-top
print('header DAG vertices, arcs, top, witness-only, 41 contains 1..40',
      len(deps),sum(map(len,deps.values())),len(top),len(extra),all(roots[i] in cl[41] for i in range(1,41)))
print('45 inherited and new',len(cl[45]&top),len(cl[45]-top))
rootids={m:i for i,m in roots.items()}
users=defaultdict(set)
homes=defaultdict(set)
omitted=[]
for i,u in roots.items():
    # earliest companion(s) reached on the way down from root i, reduced by reachability
    others={j for j,v in roots.items() if j!=i and v in cl[i]}
    reduced=others-{k for j in others for k,v in roots.items() if v in cl[j] and k!=j}
    for v in cl[i]: users[v].add(i)
    for v in cl[i].difference(*(cl[j] for j in others)): homes[v].add(i)
    assert sorted(reduced)==[int(s) for s in comp[str(i)]['direct_imports'].split(',') if s]
    omitted.extend((i,rootids[v]) for v in deps[u] if v in rootids and rootids[v] not in reduced)
print('direct file imports hidden by transitive reduction',sorted(omitted))
for m,t in tab.items():
    assert int(t['n_users'])==len(users[m])
    assert homes[m]=={int(x.split()[0]) for x in t['home'].split('+') if x}
    assert (t['where']=='top')==(m in top)
    assert (t['where']=='witness')==(m in extra)
# Independent heavy inputs from the cited registers / individual timings.
# (last part of name, rounded s, job number, source revision).
records={}
def note(j,rev,**times):
    for name,value in times.items():
        m,=[m for m in old if m.endswith('.'+name) and m in giants.keys() | {
            'QS.Lib.ClockDiskInputFiveShape','QS.Lib.ClockDiskInputFiveCompare','QS.Proofs.ClockProfileIdentity',
            'QS.Data.ClockHarmonicMatchedLast','QS.Proofs.CubicExampleRows','QS.Proofs.AlgStarDirect'}]
        records[m]=(value,j,rev)
note(33398643,'fbed7e3',TransverseInvRawNormal=45354,TransverseInvRawArea=9012,TransverseInvRawR43=11310,TransverseInvN=2549)
note(33577967,'fc8f27f',TransverseInvSignedForms=13963,TransverseInvScaledRows=10058,
     TransverseInvIsotropic=8497,TransverseInvWeights=5068,TransverseEndForceN=4778,TransverseEndSlowQuartic=3420,TransverseInvOrigin=2709)
note(33631594,'fc8f27f',TransverseInvPole=13182) # SUB note, not a result of 33631594
note(33424971,'4fccae1',PlaceMixtureJCheck=11146)
note(33547453,'20d4375',ClockOrdinaryPoleDivergentCheck=8417)
note(33402585,'cde1051',ClockZeroPlaceSlowChecks=2920)
note(33394723,'36ff150',ClockDiskInputFiveShape=21591,ClockDiskInputFiveCompare=7808)
note(33440778,'400897f',ClockProfileIdentity=10621)
note(33459018,'95f28bb',ClockHarmonicMatchedLast=12373)
note(33436240,'a5e4a00',CubicExampleRows=29085)
note(33419023,'a37c6df',AlgStarDirect=2927)
jobs=read('rounds/R24/JOBS.md')+read('rounds/pressure-verification/JOBS.md')
for m,(s,job,rev) in sorted(records.items()):
    assert float(tab[m]['rec_max_s'])==s
    log='\n'.join(l for l in jobs.splitlines() if str(job) in l)
    if str(s) not in log:
        log+='\n'.join(read(f) for f in tracked if f.endswith(str(job)+'.txt') and 'cluster_out/' in f)
        assert any(round(float(x))==s for x in re.findall(r'\b(\d+(?:\.\d+)?)\s*s\b',log)),(m,job,s)
    if git('diff','--name-only',rev,'HEAD','--',str(files[m])):
        delta=git('diff','-U0',rev,'HEAD','--',str(files[m]))
        changes=[l for l in delta if l.startswith(('+','-')) and not l.startswith(('+++','---'))]
        assert all(l.startswith('+--') for l in changes)
        print('historical source differs by comment only',m,job,rev)
print('Checked',len(records),'historical weights, giants',sum(records[m][0] for m in giants))
for m,rev in [('QS.Proofs.ClockProfileSteps','abcd6dc'),('QS.Proofs.ClockProfileSteps','d94bb28'),
              ('QS.Proofs.QuarticRigidityHalfLast','95f28bb'),('QS.Lib.ClockBoundedCheck','dd02ce8')]:
    print('same module file?',m,rev,not git('diff','--name-only',rev,'HEAD','--',str(files[m])))
# Raw run checks. Profile counters are concurrent. Keep raw counters in addition to capped shares.
def number(t,c):
    return float(tab[t][c] or 0)
wall={m:number(m,'elapsed_s') for m in files}
own={m:number(m,'own_s') for m in files}
ok={m for m in main if tab[m]['meas_status']=='ok'}
for m in files.keys()-ok:
    own[m]=wall[m]=max(wall[m],records.get(m,[0])[0])
runlog=read('rounds/R25/cluster_out/M273_main/main_33713390.txt')
def lines(log):
    return [(v[2],v[3],float(v[6]),float(v[8]),float(v[11])) for l in log.splitlines()
            if ' done QS' in l for v in [l.split()] if v[1]=='done']
def rawcheck():
    data={}
    for folder in ['modules','smoke','calib_prof','calib_plain']:
        h=sha256()
        rows={}
        for f in sorted((raw/folder).glob('*.json')):
            payload=f.read_bytes()
            h.update(f.name.encode()+b'\0'+sha256(payload).digest())
            r=json.loads(payload)
            m=r['module']
            assert m==f.stem and old[m]==(r['path'],r['sha256'])
            assert r['threads']==4 and len(set(r['cpus'].split(',')))==4 and r['job']=='33713390'
            assert '4.36.0' in r['lean'] and r['source_bytes']==files[m].stat().st_size
            assert bool(r['profile_flags'])==(folder!='calib_plain')
            a=r['main']
            assert (r['status']=='ok')==(a['rc']==0)
            if a['rc']:
                assert a['rc']==-9 and (r['status']=='timeout')==a['timed_out']
                print('failed',m,r['status'],a['wall'],a['user']+a['sys'],round(a['maxrss_kb']/2**20,2),
                      'running at start/end',r['running_at_start'],r['running_at_end'])
            else:
                assert r['olean_matches_cache'] is False
            if folder in ('modules','smoke') and r['header']['rc']:
                print('failed header',m,r['header']['wall'],r['header']['output_tail'].splitlines()[:2])
            rows[m]=r
        data[folder]=rows
        print(folder,Counter(r['status'] for r in rows.values()),'digest',h.hexdigest())
    rs=data['modules']
    assert rs.keys()==main.keys() and ok=={m for m in rs if rs[m]['status']=='ok'}
    for restart in range(3):
        done=lines((raw/'modules'/f'run_33713390_{restart}.log').read_text())
        print('restart',restart,len(done),Counter(rs[m]['host'] for m,*_ in done))
        assert {m for m,*_ in done}=={m for m in rs if int(rs[m]['restart'])==restart}
        if restart==2: assert done==lines(runlog)[:len(done)]
        for m,status,w,c,p in done:
            assert (tab[m]['meas_status'], number(m,'elapsed_s'),number(m,'cpu_s'),number(m,'peak_rss_gb'))==(status,w,c,p)
    times=Counter()
    heavy=Counter()
    neg=0
    ratios=[]
    fp=defaultdict(Counter)
    largest=Counter()
    tags=['type checking','typeclass inference','interpretation']
    for m in sorted(main):
        a,b=rs[m]['main'],rs[m]['header']
        assert number(m,'elapsed_s')==a['wall'] and number(m,'import_only_s')==b['wall']
        assert number(m,'cpu_s')==round(a['sys']+a['user'],1)
        assert number(m,'peak_rss_gb')==round(a['maxrss_kb']/1048576,2)
        assert number(m,'anon_peak_gb')==round(a['anon_peak_kb']/1048576,2)
        if m not in ok: continue
        p=dict(a['profile'])
        for line in a['output_tail'].splitlines():
            if line.startswith('\t') and line.endswith('s'):
                name,t=line.strip().rsplit(' ',1)
                if name not in p:
                    p[name]=float(t[:-2])/1000 if t.endswith('ms') else float(t[:-1])
                    largest[name]+=1
        for tag,col in zip(tags[:2]+['import'],['kernel_s','typeclass_s','main_import_s']):
            assert number(m,col)==p.get(tag,0),m
        o=a['wall']-p['import']
        assert own[m]==round(max(0,o),1)
        d=a['wall']-b['wall']
        neg+=d<0
        z=max(0,d)
        v=Counter(dict(import_profile=p['import'],cpu=a['user']+a['sys'],wall=a['wall'],header=b['wall'],
                       header_cpu=b['sys']+b['user'],own_prof=o,own_header=z,clamp=max(0,-d)))
        for k in tags:
            v[k]=p.get(k,0)
        times.update(v)
        if z>=300: ratios.append(v['cpu']/a['wall'])
        if z>=60: heavy.update(v)
        for k,val in zip(tags,[p.get(k,0) for k in tags]):
            v['cap '+k]=min(z,val)
            z-=min(z,val)
        fp['all'].update(v)
        if v['own_header']>=60: fp[tab[m]['family']].update(v)
    print('tail recoveries',largest)
    print('raw seconds',dict(times))
    print('header wall exceeds main',neg,'heavy only',dict(heavy),'median CPU/wall (>=300)',median(ratios))
    for f,c in sorted(fp.items()):
        print('header own, capped K/T/I, family',*[round(c[t],2) for t in ['own_header']+['cap '+k for k in tags]],f)
    def cpu(r):
        return r['main']['user']+r['main']['sys']
    cal=data['calib_prof']
    plain=data['calib_plain']
    for a,b,key in [(cal,plain,lambda r:r['main']['wall']),(rs,cal,lambda r:r['main']['wall']),(rs,cal,cpu)]:
        factors=[key(a[m])/key(b[m]) for m in cal]
        print('calibration ratio min, median, max',min(factors),median(factors),max(factors))
    print('median profile import, header',median(number(m,'main_import_s') for m in ok),median(number(m,'import_only_s') for m in ok))
    print('same-process import fraction all ok',times['import_profile']/times['wall'])
    print('same-process and separate-header seconds on heavy group differ by',heavy['header']-heavy['import_profile'])
    print('logged system CPU',[(m,rs[m]['main']['sys']) for m in ['QS.Lib.ClockBoundedCheck','QS.Data.ClockHarmonicMatchedLast']])
if raw.exists():
    rawcheck()
def total(group, weights=own):
    return sum(weights[m] for m in sorted(group))
print('total closure own, elapsed, witness own, missing own, ok own',
      total(top),total(top,wall),total(extra),total(top-ok),total(top&ok))
print('CPU of ok top (summed from rounded TSV)',round(sum(number(m,'cpu_s') for m in top&ok),1))
print('header and profile import of top ok',*[sum(number(m,k) for m in top&ok) for k in ('import_only_s','main_import_s')])
print('single-record sensitivity for Steps',[(s,total(top)-wall['QS.Proofs.ClockProfileSteps']+s) for s in (3675.67,4438.71)])
print('top 7 completed peaks',sorted(((number(m,'peak_rss_gb'),m) for m in ok),reverse=True)[:7])
print('shared witnesses, #39 extra, 20 and 26')
for w,g in sorted(wc.items()):
    if any(w.startswith('QS.Proofs.'+t+'_witness') for t in ('AngularRigidity','ZeroHessianRotation','CubicFirstExclusion','ParticularAlgebraicity','Rigidity')):
        print(w, len(g-top), round(total(g-top),2), round(total(g-top,wall),2))
print('CubicExampleRows witnessed by',sorted(w for w,g in wc.items() if 'QS.Proofs.CubicExampleRows' in g))
for i in [13,14,20,21,23,25,27,28,45]:
    for inclusive in (False,True):
        v={m for m in files if (i in homes[m] if inclusive else homes[m]=={i})}
        print(i, 'including shared' if inclusive else 'exclusive',len(v),round(total(v),1),'completed',round(total(v&ok),1))
print('13 and 20 exact vs pair overlap',*[round(total(m for m in files if op(homes[m])),2) for op in (lambda s:s=={13,20},lambda s:s>={13,20})])
print('five exact home sets, all/ok/percent',
      *[(h, round(total(g),1),round(total(g&ok),1),round(total(g)*100/total(top),2))
        for h in [{13},{13,20},{25},{21},{23}] for g in [{m for m in top if homes[m]==h}]])
print('five exact home sets combined',
      round(total(m for m in top if homes[m] in [{13},{13,20},{25},{21},{23}])*100/total(top),3))
for f in sorted({r['family'] for r in tab.values()}):
    g={m for m in files if tab[m]['family']==f}
    print('family sizes, own all/top/witness, peak completed',len(g),*[round(total(t)) for t in (g,g&top,g&extra)],
          max([number(m,'peak_rss_gb') for m in g&ok] or [0]),f)
print('faithfulness band',Counter('low' if wall[m]<0.67*number(m,'rec_min_s') else 'high' if wall[m]>1.5*number(m,'rec_max_s') else 'in'
      for m in ok if number(m,'rec_max_s')>=60))

# Compare schedules from an independently parsed graph. All times are weights.
def lengths(graph,weights):
    paths={}
    for m in TopologicalSorter(graph).static_order():
        before,via=max((paths[u] for u in graph[m]), default=(0.,[]))
        paths[m]=(before+weights.get(m,0),via+[m])
    return paths
def show(title,paths):
    print(title,[(i,round(paths[roots[i]][0],2)) for i in [13,20,21,22,23,25,26,29,30,41,44]])
elapsed=lengths(deps,wall)
show('actual graph, elapsed weights',elapsed)
show('actual graph, own weights',lengths(deps,own))
for i,r in roots.items():
    c=comp[str(i)]
    assert int(c['chain_into_proof_s'])==round(elapsed[r][0])
    assert int(c['closure'])==len(cl[i]) and int(c['closure_seconds'])==round(total(cl[i],wall))
    h={m for m in files if i in homes[m]}
    assert int(c['home_modules'])==len(h)
    assert abs(float(c['home_own_seconds'])-total(h))<=.501
    assert float(c['home_peak_gib'])==max(number(m,'peak_rss_gb') if m in ok else max(number(m,'peak_rss_gb'),number(m,'rec_peak_gib')) for m in h)
path=elapsed[roots[44]][1]
print('44 path length, main import sum, heavy steps',len(path),sum(number(m,'main_import_s') for m in path),[m for m in path if wall[m]>500])
for i in [20,21,25]:
    print(i,'heavy steps on its path',[m for m in elapsed[roots[i]][1] if wall[m]>500])
print('max end',max(elapsed,key=lambda m:elapsed[m][0]))
print('44 if three #13 families were free',
      round(lengths(deps,{m:v for m,v in wall.items() if not tab[m]['family'].startswith(('13 corrected','13 local','13 pole'))})[roots[44]][0]))
pr='QS.Data.TransverseInv'
n=pr+'N'
correct='QS.Proofs.TransverseInvCorrect'
rawchain={pr+'Raw'+suffix for suffix in ['Tangent','Normal','Area','R43']}
chain=rawchain|{n,correct}
# Take the actual declaration names, including the auxiliary polynomials.
aux=set()
for m in rawchain|{n}:
    src=read(files[m])
    aux.update(re.findall(r'^(?:theorem Flow|def Jet)\.(\w+)',src,re.M))
aux.remove('N')
print('intermediate declarations',len(aux),sorted(aux))
pat=re.compile(rb'\b(?:'+b'|'.join(t.encode() for t in sorted(aux))+rb')\b')
print('N definition accesses',sorted(set(re.findall(r'z\.(\w+)',read(files[n]).split('def Jet.N ')[1].split('def Jet.coN ')[0]))))
callers=set()
for m in sorted(files.keys()-chain):
    if not (closure(m)&chain): continue
    text=files[m].read_bytes()
    hits=set(pat.findall(text))
    if hits: print('other user of raw intermediates',m,hits)
    if re.search(rb'\bcorrect\b',text):
        callers.add(m)
        print('correct token',m,'in 20?',m in cl[20])
    if re.search(rb'\bfixed_r\b',text): print('fixed_r',m)
    if deps[m]&chain: print('direct outside consumer',m,'in 20?',m in cl[20])
assert len(callers)==4
for m in sorted(rawchain):
    s=read(files[m])
    for name,body in re.findall(r'theorem Flow\.(\w+)(.*?)(?=\ndef Jet|\Z)',s,re.S):
        print(name,sorted(set(re.findall(r'h\.(val_\w+)',body))&aux))
def split(g):
    outside=set().union(*(g[m] for m in chain))-chain
    graph={'base':outside}
    for m,v in g.items():
        w=set(v)
        if m not in chain and v&chain:
            w=(v-chain)|{'base'}
        if m in callers: w.add(correct)
        graph[m]=w
    return graph
changed=split(deps)
show('zero cost split',lengths(changed,wall))
for i in [13,20,22,23,26,29,30]:
    print(i,'after split retains raw chain?',bool(rawchain&closure(roots[i],changed)))
rec={m:number(m,'rec_max_s') for m in old}
print('records top',total(top,rec),'top ten',sum(sorted([rec[m] for m in top],reverse=True)[:10]))
print('records homes, without new 45')
for h in [{13},{13,20},{25},{21},{23}, set(range(1,13))|set(range(14,20))|set(range(31,44)),
          set(range(1,45))-{13,20,21,23,25,27}]:
    v={m for m in top if (homes[m]-{45}==h if len(h)<3 else homes[m]-{45}<=h)}
    print(min(h),len(h),'companions, modules, seconds',len(v),round(total(v,rec),1))
print('records by 13 families',[(f,round(total([m for m in old if tab[m]['family'].startswith(f)],rec))) for f in ('13 corrected','13 pole','13 local')])
show('records using modules.tsv',lengths(deps,rec))
show('records split using modules.tsv',lengths(changed,rec))
# Only N and Correct (+fixed, fixed_r) move early. Charge for the entire N and Correct modules
# AGAIN as an illustrative cost for those early files. Retain all old weights downstream.
g={m:set(v) for m,v in deps.items()}
g['Ndef']={pr+'Corrections',pr+'DegreeFour'}
g['CorrectBase']={'Ndef','QS.Proofs.TransverseInvAssemble'}
for m in files.keys()-chain:
    for olddep,newdep in [(n,'Ndef'),(correct,'CorrectBase')]:
        if olddep in g[m]:
            g[m].remove(olddep)
            g[m].add(newdep)
    if m in callers: g[m].add(correct)
g[n].add('Ndef')
g[correct].add('CorrectBase')
for charge in [0,wall[n]]:
    rates={**wall,'Ndef':charge,'CorrectBase':wall[correct]}
    show('N and Correct bases charge %.2f + %.2f'%(charge,wall[correct]),lengths(g,rates))
# Test removing just the spurious wait between the fifth-order reductions, keeping
# the cheap final conjunction at zero weight. This ignores resource conflicts.
g2={m:set(v) for m,v in deps.items()}
shape='QS.Lib.ClockDiskInputFiveShape'
compare='QS.Lib.ClockDiskInputFiveCompare'
assert g2[compare]=={shape}
g2['columns']=g2[shape]
g2[compare].add('columns')
show('columns independent of shape',lengths(g2,{**wall,'columns':wall[compare],compare:0}))
print('complete')
