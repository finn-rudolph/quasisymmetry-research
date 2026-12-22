"""Private publication helpers. Paths are relative to the archived package."""
from pathlib import Path
import re, subprocess, tarfile, shutil
WORK = Path(__file__).resolve().parent
MHD = WORK.parents[2]
ROOT = MHD.parent / 'quasisymmetry-lean'
SRC = WORK / 'original/lean-pressure'
REV = '19cf36c81e865d00ca3a7faeffbc1caf5ccdc57b'
BASE = ('.gitignore', 'lakefile.toml', 'lake-manifest.json', 'lean-toolchain')
TEST_ONLY = {'QS.Statements.ClosedFrenetCircle_witness', 'QS.Proofs.ClosedFrenetCircle_witness', 'QS.Lib.AngularDetSecond'}

def archive():
    if SRC.exists(): return
    SRC.parent.mkdir(exist_ok=True)
    with subprocess.Popen(['git','-C',str(MHD),'archive',REV,'lean-pressure'],stdout=subprocess.PIPE) as p:
        with tarfile.open(fileobj=p.stdout,mode='r|') as t:
            for entry in t:
                if entry.isfile(): t.extract(entry, SRC.parent, filter='data')
        assert p.wait()==0

def modules(tree):
    return {'.'.join(f.relative_to(tree).with_suffix('').parts):f for f in (tree/'QS').rglob('*.lean')}

def deps(files):
    return {k:set(re.findall(r"^(?:public )?import (QS\.[^\s]+)",f.read_text(),re.M)) for k,f in files.items()}

def reach(graph,roots):
    visited=set()
    todo=set(roots)
    while todo:
        n=todo.pop()
        visited.add(n)
        todo|=(graph[n]-visited)
    return visited

def main():
    archive()
    files=modules(SRC)
    graph=deps(files)
    roots=set(graph)-set.union(*graph.values())
    public=reach(graph,(k for k in roots if not k.startswith('QS.Tests.')))
    omitted={k for k in set(files)-public if not k.startswith('QS.Tests.')}
    assert omitted==TEST_ONLY
    assert not any(k.startswith('QS.Tests.') for k in public)
    print(f'{len(files)} modules. Retain {len(public)}. Omit {len(files)-len(public)-len(omitted)} tests plus {sorted(omitted)}')
    for f in [*(files[k] for k in sorted(public)), SRC/'QS.lean', *(SRC/k for k in BASE)]:
        dest=ROOT / f.relative_to(SRC)
        assert not dest.exists(), dest
        dest.parent.mkdir(parents=True,exist_ok=True)
        if f.name in ['lakefile.toml', 'lake-manifest.json']:
            assert f.read_text().count('"qsPressure"')==1
            dest.write_text(f.read_text().replace('"qsPressure"','"quasisymmetry"'))
        else: shutil.copyfile(f,dest)
    (ROOT/'statements').mkdir(exist_ok=True)

if __name__=='__main__': main()
