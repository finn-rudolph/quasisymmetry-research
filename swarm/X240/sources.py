"""Run the source construction, with no Lean calls. Verify private sources against logs.
Usage from repository root: swarm/sw run X240 swarm/X240/sources.py > swarm/X240/sources.json
"""
from pathlib import Path
import json, os, subprocess, sys, tempfile

drivers = {
    "027ce04": ["Bound","Full","Half","half"],
    "00578b6": ["columns","algebra","slices","coarse","longU","longV"],
    "2803dff": ["pilot"],
    "cb34c76": ["before"],
    "40ec95c": ["profiles"],
    "f32f1a6": ["repilot","detpair"],
    "c229a90": ["clip","stack"],
}
data = {"slices":"be732a7",**{g:"5483043" for g in ("half","longU","longV","coarse")}}


def capture(groups):
    import runpy, re
    sys.path.insert(0,str(Path("../swarm/X240").resolve()))
    import meter
    result={}
    def signature(root,specs):
        # Compare binders and goal text up to whitespace in the actual timed
        # files. Names from section variables are additionally checked by Lean.
        short=root.split('.')[-1]
        pattern=r"^theorem (?:[\w.]+\.)?"+re.escape(short)+r"(?=\s)(.*?)(?: := (?:by|fun)\b| :=\n)"
        hits=[m for s in specs.values() if short in s
              for m in re.findall(pattern,s,re.S|re.M)]
        assert len(hits)==1,(group,root,len(hits))
        header=' '.join(hits[0].split())
        assert 'theorem ' not in header and len(header)<200000, (root,header[:100])
        return meter.sha(header)

    def inspect(base,label,specs,roots,threads,seconds,ceiling):
        assert set(roots)<=set(specs)
        assert label not in arms
        arm = arms[label]=dict(j=threads,seconds=seconds,modules={})
        if group!="coarse":
            arm["targets"]={root:signature(root,specs) for rs in roots.values() for root in rs}
        for name,s in specs.items():
            assert s.startswith("module\n")
            assert not re.search(r'\b(?:sorry|admit|native_decide)\b',s), (group,label,name)
            rs=roots.get(name,[])
            s+=''.join('\n#print axioms '+r+'\n' for r in rs)
            if os.environ.get("X240_EXTRACT")==group+"/"+label:
                output=Path(os.environ["X240_DIR"])
                output.mkdir(exist_ok=True)
                (output/(name+".lean")).write_text(s)
            arm['modules'][name] = dict(sha=meter.sha(s),roots=rs,
                checks=s.count("decide +kernel"),size=len(s.encode()))
        return True
    meter.emit=lambda *a,**k: None
    meter.probe=lambda: {}
    meter.bench=inspect
    for group in groups:
        os.environ.update(X_THREADS='4' if group in ("pilot","repilot","detpair","stack") else '8',LEAN_PATH='')
        program="run" if group in drivers["027ce04"] else "extra"
        sys.argv=[program+".py",group]
        arms=result[group]={}
        runpy.run_module(program,run_name='__main__')
    print(json.dumps(result))


def unpack(dest,rev,paths):
    with subprocess.Popen(["git","archive",rev,*paths],stdout=subprocess.PIPE) as src:
        subprocess.run(["tar","-xf","-","-C",dest],stdin=src.stdout,check=True)
    assert src.returncode==0


def full(rev):
    return subprocess.check_output(["git","rev-parse",rev]).decode().strip()


def all_sources():
    out={}
    if "X240_EXTRACT" in os.environ:
        os.environ["X240_DIR"]=str(Path(tempfile.mkdtemp(prefix="inspect-",dir="swarm/X240/scratch")).resolve())
        print(os.environ["X240_DIR"],file=sys.stderr)
    for r,groups in drivers.items():
        for rev in sorted({data.get(g,r) for g in groups}):
            gs=[g for g in groups if data.get(g,r)==rev]
            with tempfile.TemporaryDirectory(dir="swarm/X240/scratch") as td:
                p=Path(td)
                paths=["swarm/X240"]
                if "pilot" in gs or "repilot" in gs: paths+=["swarm/M209/bench/lean/Mono.lean"]
                unpack(p,r,paths)
                unpack(p,rev,["lean-pressure/QS"])
                lp=p/"lean-pressure"
                (lp/"scratch").mkdir()
                profiles=json.loads(subprocess.check_output(
                    [sys.executable,str(Path(__file__).resolve()),*gs],cwd=lp))
                for g in gs:
                    out[g]=dict(driver=full(r),source=full(rev),arms=profiles[g])
    # Match each arm and target, including the two separate raw half routes.
    for g,d in out.items():
        seen={}
        for label,arm in d["arms"].items():
            if g=="coarse": continue
            key=label.split("-")[0]
            names={n.replace(".M209Mono.",".").replace("_mono","_input"):h
                   for n,h in arm["targets"].items()}
            if names and key not in ("raw","end"):
                assert names==seen.setdefault(key,names),(g,key,label)
    es=out["half"]["arms"]
    assert {**es["raw-U-8-0"]["targets"],**es["raw-V-8-0"]["targets"]}==es["end-split-8-0"]["targets"]
    for letter in "UV":
        short=es["raw-"+letter+"-8-0"]
        long=out["long"+letter]["arms"]["retry-"+letter+"-8-0"]
        assert short["modules"]==long["modules"] and short["targets"]==long["targets"]
    for k,arm in out["stack"]["arms"].items():
        assert arm["modules"]==out["repilot"]["arms"][k]["modules"]
    assert (out["clip"]["arms"]["Bound-files-8-0"]["modules"]==
            out["before"]["arms"]["Bound-files-8-0"]["modules"])
    print(json.dumps(out,separators=(',',':')))

if __name__=='__main__':
    if sys.argv[1:]: capture(sys.argv[1:])
    else: all_sources()
