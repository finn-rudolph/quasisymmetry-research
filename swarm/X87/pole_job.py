"""Rebuild the pole reduction, lint the inputs and solve in a private output directory."""
import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import sys


LANE=Path(__file__).resolve().parent


def main():
    p=argparse.ArgumentParser()
    p.add_argument("output",type=Path)
    p.add_argument("--mode",choices=["complex","rational"],required=True)
    p.add_argument("--prime",type=int,default=65521)
    p.add_argument("--threads",type=int,default=4)
    p.add_argument("--seconds",type=int,default=21600)
    p.add_argument("--small",action="store_true")
    o=p.parse_args()
    out=o.output.resolve();out.mkdir(exist_ok=True,parents=True)
    data=out/"data";data.mkdir(exist_ok=True)
    env=dict(os.environ,X87_POLE_SCRATCH=str(data))
    repo=LANE.parent.parent
    def call(script,args,label):
        print("running",label,flush=True)
        log=out/(label+".txt")
        # Resume completed stages after preemption. Include the input and options
        # so that changing the prime, chart or depth invalidates the stage.
        stamp=out/(label+".done")
        signature=hashlib.sha256(repr((script,list(map(str,args)))).encode())
        for word in [LANE/(script+".py"),*args[:1]]:
            if isinstance(word,Path) and word.is_file():
                signature.update(word.read_bytes())
        key=signature.hexdigest()
        if label.startswith("solve_") and stamp.is_file() and stamp.read_text()==key and log.is_file():
            return
        with log.open("w") as fd:
            proc=subprocess.run([sys.executable,str(LANE/(script+".py")),*map(str,args)],
                                cwd=repo,env=env,stdout=fd,stderr=subprocess.STDOUT)
        if proc.returncode:
            print(log.read_text()[-900:],flush=True)
            raise SystemExit(proc.returncode)
        if label.startswith("solve_"):
            stamp.write_text(key)
    def ensure(file,sha,script,args):
        path=data/file
        if not path.exists() or hashlib.sha256(path.read_bytes()).hexdigest()!=sha:
            call(script,args,script)
        if hashlib.sha256(path.read_bytes()).hexdigest()!=sha:
            raise RuntimeError("regenerated data hash differs: "+file)
    ensure("full7.json","1241708142652340bfee61fc4c2c4976fdc581ed1b6d7226ef28f6f83ddd4684",
           "full_jets",["7","--tag","full7"])
    ensure("fullg7.json","d65280132786c85d265dc6238d8cb6fc908e447e040e92ad790cbd99bc75e02f",
           "full_elim",["7","--ix","--disc","--set","c21=0","--tag","fullg"])
    ensure("fullscalar.json","725d45bc7e06a16a80b2c10d57fefa0ba67bfb964646293e14e795c4db608894",
           "full_scalar",["fullg7"])
    if o.mode=="rational":
        path=out/"physical_Q.ms"
        args=[5,"--physical","--prime",0,"--weight",1,"--file",path]
        if o.small:args.extend(["--set","v=1","--set","R=2"])
        call("pole_system",args,"write_rational")
        call("pole_singular",[path,"--method","slimgb","--timeout",o.seconds,"--rss",36],"rational_basis")
        print((out/"rational_basis.txt").read_text()[-900:],flush=True)
        return
    for depth in (6,7):
        path=out/f"complex_{depth}.ms";ans=out/f"complex_{depth}.out"
        args=[depth,"--prime",o.prime,"--weight",4,"--file",path]
        if o.small:args.extend(["--set","v=1","--set","R=2","--set","U=3"])
        call("pole_system",args,f"write_{depth}")
        params=[path,ans,"--threads",o.threads,"--timeout",o.seconds]
        call("solve_pole",params+["--linear",44],f"solve_{depth}_44")
        text=(out/f"solve_{depth}_44.txt").read_text()
        print(text.strip(),flush=True)
        if "unit True" in text:return
        call("solve_pole",params+["--linear",2],f"solve_{depth}_2")
        exact=(out/f"solve_{depth}_2.txt").read_text()
        print(exact.strip(),flush=True)
        if "unit True" in exact:return


if __name__=="__main__":
    main()
