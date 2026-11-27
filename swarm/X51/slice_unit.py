# Last updated 2026-11-27 15:28 by X51
"""Singular controls for explicitly selected finite-field slices."""
import argparse
from pathlib import Path
from qslib import singular


def main():
    p=argparse.ArgumentParser()
    p.add_argument("input",type=Path)
    p.add_argument("cuts",nargs="*")
    args=p.parse_args()
    ring,ideal=singular.from_msolve_input(args.input,ideal_name="JJ")
    lines=[ring,ideal]
    for cut in args.cuts:
        name,raw=cut.split("=")
        assert name.isidentifier()
        lines.append(f"JJ=subst(JJ,{name},{int(raw)});")
    lines.append("ideal KK=std(JJ);")
    lines.append(singular.emit("unit","reduce(1,KK)==0"))
    answer=singular.run("\n".join(lines),timeout=30)
    print(args.input.name,args.cuts,answer.summary(),answer.values,flush=True)
    if not answer.ok or answer.values.get("unit")!="1":
        raise SystemExit(3)


if __name__=="__main__":
    main()
