"""Small reruns on disposable copies. Use the project Python, with M179's shim only for its scripts."""
from pathlib import Path
import os, subprocess, sys, tempfile, shutil, hashlib
from time import monotonic

base = Path("swarm/M179")
def run(script, args=(), ref=None, skip=0, shim=True):
    start=monotonic()
    env=os.environ.copy()
    env["PYTHONPATH"]=os.pathsep.join((["swarm/M179/shim"] if shim else [])+["swarm/M179",os.environ["PYTHONPATH"]])
    raw=subprocess.check_output([sys.executable,str(base/(script+".py")),*args],env=env)
    print(script,*args,"%.2fs"%(monotonic()-start),flush=True)
    if ref:
        original=(base/(ref+".txt")).read_bytes()
        assert raw.splitlines(keepends=True)[skip:]==original.splitlines(keepends=True)[skip:],ref
        print("match",ref+".txt","skipping first",skip,"timing lines")
    else:
        print(raw.decode().rstrip())

root = Path.cwd()
scratch=base/"scratch"
with tempfile.TemporaryDirectory(dir=scratch) as tmp:
    dest=Path(tmp)
    for p in ["swarm/M23","swarm/X87","rounds"]:
        (dest/p).parent.mkdir(exist_ok=True,parents=True)
        (dest/p).symlink_to(root/p)
    shutil.copytree(base,dest/base,ignore=shutil.ignore_patterns("review","scratch",".claude"))
    (dest/scratch).mkdir()
    for p in ("exact_all.json","keep7.json","keep8.json","keep8b.json"):
        shutil.copyfile(scratch/p,dest/scratch/p)
    try:
        os.chdir(dest)
        run("brief/pilot",ref="brief/pilot",shim=False)
        run("test_shim")
        run("jetorders")
        for s in ["variation","topweight"]:
            run(s,ref=s,skip=2)
        run("reduce7",ref="reduce7")
        run("reduce7",[str(scratch/"exact_all.json")],"reduce7_own_exact")
        run("reduce7",[str(scratch/"keep7.json"),"2147483647"],"reduce7_own_modp")
        run("final_system",ref="final_system")
        assert (base/"system.json").read_bytes()==(root/base/"system.json").read_bytes()
        print("matched system.json")
        for suffix,prime in [("","2147483647"),("b","1000000007")]:
            run("reduce8",[str(scratch/("keep8"+suffix+".json")),prime],"reduce8"+suffix)
    finally:
        os.chdir(root)
