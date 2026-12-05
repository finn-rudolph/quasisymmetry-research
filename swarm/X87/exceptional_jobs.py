"""Rebuild and check an unconstrained exceptional-slope system, then compute a rational basis."""
import argparse
from hashlib import sha256
from pathlib import Path
import os
import subprocess
import sys


LANE=Path(__file__).resolve().parent
HASHES={0:"120c6007db90ec2ee12b02b3f7587f9bacb1d734d7501c836b8f34cc593d0d23",
        1:"bc31149f30d2005c50990dd748fcee3900e5c708c6868157bfb827907ee857dd"}


def main():
    p=argparse.ArgumentParser()
    p.add_argument("output",type=Path);p.add_argument("slope",type=int,choices=[0,1])
    p.add_argument("--seconds",type=int,default=7000);p.add_argument("--small",action="store_true")
    o=p.parse_args()
    out=o.output.resolve();out.mkdir(exist_ok=True,parents=True)
    data=out/"data";data.mkdir(exist_ok=True)
    env=dict(os.environ,X87_POLE_SCRATCH=str(data))
    def call(script,args,label):
        log=out/(label+".txt")
        print("running",label,flush=True)
        with log.open("w") as stream:
            op=subprocess.run([sys.executable,str(LANE/(script+".py")),*map(str,args)],env=env,cwd=LANE.parent.parent,
                              stdout=stream,stderr=subprocess.STDOUT)
        if op.returncode:
            print(log.read_text()[-550:],flush=True)
            raise SystemExit(3)
    for name,digest,script,args in [
        ("full7","1241708142652340bfee61fc4c2c4976fdc581ed1b6d7226ef28f6f83ddd4684","full_jets",[7,"--tag","full7"]),
        (f"exc{o.slope}_7",HASHES[o.slope],"full_elim",[7,"--set",f"X1={o.slope}","--set","c21=0","--tag",f"exc{o.slope}_"])]:
        file=data/(name+".json")
        if not file.exists() or sha256(file.read_bytes()).hexdigest()!=digest:
            call(script,args,script)
        assert sha256(file.read_bytes()).hexdigest()==digest
    depth=5 if o.slope==0 else 6
    file=out/"exceptional_Q.ms"
    args=[o.slope,depth,"--file",file,"--prime",0,"--weight",1]
    if o.small:args.extend(["--set","N=1","--set","i=2","--set","p=3"])
    call("slope_scalars",args,"write_rational")
    call("pole_singular",[file,"--method","std","--timeout",o.seconds,"--rss",42],"rational_basis")
    print((out/"rational_basis.txt").read_text().strip(),flush=True)


if __name__=="__main__":
    main()
