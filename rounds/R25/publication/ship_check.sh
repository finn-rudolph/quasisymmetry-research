#!/usr/bin/env bash
# Orchestrator: independent check of ~/Code/quasisymmetry-lean before the user publishes it. Reads the public folder,
# changes nothing there. Usage: ship_check.sh <empty output directory>
set -euo pipefail
pub=$HOME/Code/quasisymmetry-lean mhd=$HOME/Code/mhd out=${1:?output directory}
mkdir -p "$out"; test -z "$(ls -A "$out")"
# A snapshot of exactly what a first commit would hold (.gitignore respected), as a commit of a private repository.
git init -q "$out/snap"
git -C "$out/snap" config core.excludesFile /dev/null
git --git-dir="$out/snap/.git" --work-tree="$pub" add -A
git --git-dir="$out/snap/.git" --work-tree="$pub" -c user.name=snapshot -c user.email=snapshot@example.invalid commit -qm snapshot
rev=$(git -C "$out/snap" rev-parse HEAD)
git -C "$out/snap" archive --format=tar --prefix=lean-pressure/ "$rev" >"$out/ORCH-ship-$rev.tar"
git -C "$out/snap" archive "$rev" --prefix=x/ | tar -xf - -C "$out"
echo "snapshot $rev, $(git -C "$out/snap" ls-files | wc -l) files, $(du -sh "$out/x" | cut -f1), sha256 $(sha256sum <"$out/ORCH-ship-$rev.tar" | cut -c1-16)"
python3 -I - "$out/x" "$mhd" <<'PY'
import re,sys,os,subprocess,io,tarfile
x,mhd=sys.argv[1:]
def strip(s):
    o=[];i=0;d=0;n=len(s)
    while i<n:
        if d==0 and s[i]=='"':
            j=i+1
            while j<n and s[j]!='"': j+=2 if s[j]=='\\' else 1
            o.append(s[i:j+1]); i=j+1
        elif s.startswith('/-',i): d+=1;i+=2
        elif d and s.startswith('-/',i): d-=1;i+=2
        elif d: i+=1
        elif s.startswith('--',i):
            j=s.find('\n',i); i=n if j<0 else j
        else: o.append(s[i]);i+=1
    return ' '.join(''.join(o).split())
t=tarfile.open(fileobj=io.BytesIO(subprocess.check_output(['git','-C',mhd,'archive','19cf36c','lean-pressure/QS','lean-pressure/QS.lean'])))
old={m.name[14:]:t.extractfile(m).read().decode() for m in t if m.isfile()}
new={}
for d,_,fs in os.walk(x):
    for f in fs:
        p=os.path.join(d,f); r=os.path.relpath(p,x)
        if r.endswith('.lean'): new[r]=open(p,encoding='utf-8').read()
bad=[r for r in new if r not in old or strip(new[r])!=strip(old[r])]
gone=sorted(set(old)-set(new)); print('Lean files',len(new),'code differs in',bad[:5],len(bad)); print('left out besides tests:',[g for g in gone if not g.startswith('QS/Tests/')],'tests',sum(g.startswith('QS/Tests/') for g in gone))
G={r:re.findall(r'^(?:(?:public|meta|private) )*import (?:all )?(QS\.[.\w]+)',s,re.M) for r,s in new.items()}
print('dangling imports',[(r,i) for r in G for i in G[r] if i.replace('.','/')+'.lean' not in new][:5])
pats={'lane name':r'\b[XM]\d{2,3}\b(?!\w)','internal path':r'\b(swarm|rounds|knowledge)/|lean-pressure|\brules/','graph id':r'\[[0-9a-f]{8}\]','agent words':r'\bORCH\b|\borchestrat|\bthe user\b|\breferee|\bREVIEW\b|\bfrozen\b|\bFAITHFUL\b|\bAstra\b|\bOpus\b|\bCodex\b|\bFable\b|\blane\b','personal':r'USER|/home/|d92\b(?=/)|@(gmail|mit|t-online)|engaging|orcd','commit hash':r'\b(?=[0-9a-f]*[a-f])(?=[0-9a-f]*\d)[0-9a-f]{7,40}\b','bare number':r"\b(1[0-9]|2[0-9]|3[0-9]|4[0-5])[′FHKEC]\b|\b19π",'todo':r'TODO'}
for k,p in pats.items():
    hits=[]
    for d,_,fs in os.walk(x):
        for f in fs:
            r=os.path.relpath(os.path.join(d,f),x)
            if r in('LICENSE','lake-manifest.json'): continue
            for i,l in enumerate(open(os.path.join(d,f),encoding='utf-8',errors='replace'),1):
                if len(l)<3000 and re.search(p,l): hits.append((r,i,re.search(p,l)[0]))
    print(f'{k}: {len(hits)}',hits[:6])
miss=[]
for d,_,fs in os.walk(x):
    for f in fs:
        if f.endswith('.md'):
            p=os.path.join(d,f)
            for l in re.findall(r'\]\(([^)\s]+)\)',open(p,encoding='utf-8').read()):
                if '://' in l or l.startswith('#'): continue
                if not os.path.exists(os.path.normpath(os.path.join(d,l.split('#')[0]))): miss.append((os.path.relpath(p,x),l))
print('broken links',len(miss),miss[:6])
big=[(os.path.getsize(os.path.join(d,f)),f) for d,_,fs in os.walk(x) for f in fs]; print('largest files (MB)',[(round(s/1e6,1),f) for s,f in sorted(big,reverse=True)[:3]])
PY
echo "$rev" >"$out/rev"
