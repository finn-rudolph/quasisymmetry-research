"""Audit provenance and write the local/cluster replay catalogue. Invoke through swarm/sw run X106."""
import functools
import hashlib
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
LEAN=ROOT/"lean"
SCRATCH=ROOT/"scratch/X106"
sys.path.insert(0,str(LEAN))
import check

REMOTE={
    "NZeroC3D135N560Accept":("f9956642","32549735, 7m36s, largest Lean process 6.9 GB"),
    "NZeroC3D123N560Accept":("f9956642","32549735, 7m00s, largest Lean process 6.9 GB"),
    "M155Alt1R2FiniteClosings":("f9956642","32549735, 1m48s, largest Lean process 7.3 GB"),
    "M164NormsAccept":("8ebdf705","32550352, 65s, largest Lean process 4.7 GB"),
}

@functools.cache
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

@functools.cache
def dependencies(rel):
    f=LEAN/rel
    imports=re.findall(r"^(?:public )?import (QS(?:\.\w+)+)$",f.read_text(),re.M)
    out={rel}
    for m in imports:
        out.update(dependencies(m.replace(".","/")+".lean"))
    return out


def main():
    register=(LEAN/"STATEMENTS.md").read_text()
    rows,reg_errors=check.read_register(str(LEAN))
    files=check.project_files(str(LEAN))
    problems=list(reg_errors)
    all_sources=set()
    for rel,r in rows.items():
        path=LEAN/rel
        if r["state"]=="frozen" and (not path.exists() or sha(path)!=r["sha"]):
            problems.append("frozen hash mismatch "+rel)
    for rel in files:
        if rel.startswith(("QS/Defs/","QS/Statements/","QS/Data/")) and rel not in rows:
            problems.append("unregistered "+rel)
    own={s.split("`")[1]:s for s in register.splitlines() if s.startswith("| `QS/") and "| draft X106 |" in s}
    for rel,entry in own.items():
        path=LEAN/rel
        if path.stat().st_size>=2000000: problems.append("too large "+rel)
        if not rel.startswith("QS/Data/"): continue
        if "output sha256 "+sha(path) not in entry: problems.append("wrong output digest "+rel)
        headers=re.findall(r"^-- sha256 (.+) ([0-9a-f]{64})$",path.read_text(),re.M)
        if not headers: problems.append("missing source digests "+rel)
        for src,h in headers:
            all_sources.add(src)
            if sha(ROOT/src)!=h: problems.append("source digest "+src)
    problems.extend(check.forbidden(str(LEAN),files))
    latest={}
    for log in sorted([*SCRATCH.glob("*.txt"),*(SCRATCH/"replays").glob("*.txt")],key=lambda l:l.stat().st_mtime):
        if log.name=="lint64.txt": continue
        for n,t in re.findall(r"✔[^\n]*?Built QS\.Proofs\.(\w+) \(([^)]+)\)",log.read_text(errors="replace")):
            latest[n]=t
    report=["# X106 kernel acceptance catalogue. Local builds use LEAN_NUM_THREADS=1, cores 12–15.",
            "# Each entry refers to QS.Statements.<name>, QS.Proofs.<name> and theorem QS.<name>.proof.",
            "# Cluster results are the orchestrator's recorded exit-zero builds at the listed commits.",
            "# A resource stop or an unbuilt target has no Boolean checker verdict.",
            "name\tstatus\tevidence\tregistered source"]
    counts=Counter()
    for rel in sorted(own):
        if not rel.startswith("QS/Statements/"): continue
        n=Path(rel).stem
        proof="QS/Proofs/"+n+".lean"
        source=check.strip_lean((LEAN/proof).read_text())
        if re.search(r"\b(sorry|admit|sorryAx)\b",source): problems.append("admitted proof "+proof)
        olean=LEAN/".lake/build/lib/lean"/("QS/Proofs/"+n+".olean")
        used=dependencies(proof)
        meta=SCRATCH/"replays"/(n+".tsv")
        source_time=max((LEAN/p).stat().st_mtime for p in used)
        # Lake can reuse a downstream olean when a dependency changes only in a comment.
        # In that case the successful explicit target build is newer than the source.
        checked_after=meta.is_file() and meta.stat().st_mtime>=source_time and meta.read_text().split("\t")[1]=="0"
        current=olean.exists() and (olean.stat().st_mtime>=source_time or checked_after)
        if n in REMOTE:
            commit,details=REMOTE[n]
            cp=subprocess.run(["git","diff","--quiet",commit,"--",*("lean/"+p for p in sorted(used))],cwd=ROOT)
            assert cp.returncode==0, "cluster target or imports changed: "+n
            state="PASS cluster"
            evidence=commit+" job "+details
        elif current:
            state="PASS local"
            evidence="lake build QS.Proofs."+n+(" ("+latest[n]+")" if n in latest else " (current olean)")
        elif meta.exists():
            _,rc,t,k=meta.read_text().strip().split("\t")
            state="memory stop" if k!="0" else "time stop" if rc=="3" else "build error" if rc!="0" else "stale"
            evidence=f"exit {rc}, {t}s, {k} OOM kill(s)"
        elif n=="M155Alt1R2SqrtFiniteW2ne1TreeAccept" and (SCRATCH/"pilot2.txt").is_file() and "stopped after 900s" in (SCRATCH/"pilot2.txt").read_text():
            state="time stop"
            evidence="workstation multi-target batch stopped after 900s while checking this tree"
        else:
            state="pending"
            evidence="no current proof artifact"
        registered_source=own[rel].split("|")[3].split("; `swarm/sw run")[0].strip()
        report.append("\t".join([n,state,evidence,registered_source]))
        counts[state]+=1
    report.extend(["","# "+str(dict(counts)), f"# {len(own)} draft register entries, {len(all_sources)} input paths audited."])
    (ROOT/"swarm/X106/kernel_status.txt").write_text("\n".join(report)+"\n")
    print(counts,flush=True)
    if problems:
        print("\n".join(dict.fromkeys(problems)))
        return 1
    print("Register, frozen hashes, input/output digests, size limits and project's forbidden-source scan passed.")
    return 0


if __name__=="__main__":
    sys.exit(main())
