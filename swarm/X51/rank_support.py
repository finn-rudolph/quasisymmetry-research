# Last updated 2026-11-27 15:09 by X51
"""Read the exact R=0 bases and describe their support."""
import argparse
import hashlib
from pathlib import Path
from qslib import msolve, singular

LANE=Path(__file__).resolve().parent


def main():
    p=argparse.ArgumentParser()
    p.add_argument("stem")
    p.add_argument("--primes",action="store_true")
    args=p.parse_args()
    path=LANE/"scratch"/(args.stem+".ms.out")
    a=msolve.read_answer(path,mode="g2")
    if not a.ok:
        raise SystemExit(3)
    print("basis sha256",hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)
    script=singular.ring(a.char,a.variables)+f"ideal BB={','.join(a.basis)};\n"
    script+='attrib(BB,"isSB",1); print("dim "+string(dim(BB)));'
    if args.primes:
        script += """
LIB "primdec.lib";
list qq=minAssGTZ(BB);
int i; int j;
ideal pp;
for(i=1;i<=size(qq);i++){
  pp=std(qq[i]);
  print("component "+string(i)+" dim "+string(dim(pp))+" generators "+string(size(pp)));
  for(j=1;j<=size(pp);j++){
    if(size(pp[j])<20){print(pp[j]);}
  }
}
"""
    run=singular.run(script,timeout=90,script_path=path.with_suffix(".sing"))
    print(run.summary(),run.output.strip(),flush=True)
    if not run.ok:
        raise SystemExit(3)


if __name__=="__main__":
    main()
