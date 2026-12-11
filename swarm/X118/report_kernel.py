"""Catalogue the X118 proofs after a successful Lake --no-build check of the listed modules."""
import csv
import re
from collections import Counter
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
SCRATCH=ROOT/"scratch"
LOGS=SCRATCH/"X118/replays"


def main():
    no_build=(SCRATCH/"x118_current.log").read_text()
    assert "All targets up-to-date" in no_build
    current=set((SCRATCH/"x118_current.txt").read_text().splitlines())
    with (HERE/"statement_changes.tsv").open() as f:
        names=[row[0] for row in list(csv.reader(f,delimiter="\t"))[1:]]
    assert current <= set(names)
    evidence={}
    # The multi-target field batch identifies two specific killed Lean processes.
    for p in SCRATCH.glob("x118_*.log"):
        for name in re.findall(r"✖ [^\n]*Building QS\.Proofs\.(\w+)[^\n]*\n[^✖✔]*?Lean exited with code 137",
                               p.read_text(errors="replace")):
            evidence[name]=("memory stop","Lean process exited 137 in the 4 GiB scope")
    for p in LOGS.glob("*.tsv"):
        name,rc,seconds,oom=p.read_text().strip().split("\t")
        if int(oom) and int(rc):
            evidence[name]=("memory stop",f"{oom} cgroup OOM kill(s), {seconds}s, exit {rc}")
        elif int(rc):
            txt=p.with_suffix(".log").read_text()
            evidence[name]=("time stop" if "stopped after" in txt else "unfinished",
                            f"{seconds}s, exit {rc}; no completed acceptance")
    # The 123 order-560 proof was kernel-checked on its unchanged body and inputs by X106.
    previous="NZeroC3D123N560Accept"
    evidence.setdefault(previous,("PASS prior cluster","X106 job 32549735 at f9956642, E8 docstring only"))
    rows=[]
    for name in sorted(names):
        if name in current:
            status,detail="PASS current","Lake verified QS.Proofs."+name+" is up to date"
        else:
            status,detail=evidence.get(name,("pending","no current local proof artifact"))
        rows.append((name,status,detail))
    with (HERE/"kernel_status.tsv").open("w") as f:
        csv.writer(f,delimiter="\t",lineterminator="\n").writerows([("QS proposition","kernel status","evidence"),*rows])
    print(dict(sorted(Counter(r[1] for r in rows).items())))


if __name__=="__main__":
    main()
