"""Summarize pilot logs: python3 swarm/M167/pilot/table.py [names...] (from the repository root).
For each log: exit, the profiler's per-declaration kernel times (pass, control), interpretation times
(native_decide), elaboration and compilation totals, wall time and peak RSS."""
import re
import sys
from pathlib import Path

LOGS = Path(__file__).resolve().parent / "logs"


def parse(path):
    s = path.read_text(errors="replace")
    d = {"name": path.stem}
    m = re.search(r"^exit (\d+)", s, re.M)
    d["exit"] = m.group(1) if m else "?"
    d["kernel"] = [x for x in re.findall(r"^type checking took ([\d.]+m?s)", s, re.M)]
    d["interp"] = re.findall(r"interpretation of \S+ took ([\d.]+m?s)", s)
    d["ring"] = re.findall(r"^ring took ([\d.]+m?s)", s, re.M)
    for key, pat in (("elab", r"^\s*elaboration ([\d.]+m?s)$"), ("tc_total", r"^\s*type checking ([\d.]+m?s)$"),
                     ("lcnf", r"^\s*compilation \(LCNF base\) ([\d.]+m?s)$"),
                     ("ir", r"^\s*compilation \(IR\) ([\d.]+m?s)$")):
        m = re.search(pat, s, re.M)
        d[key] = m.group(1) if m else ""
    m = re.search(r"Elapsed \(wall clock\) time \(h:mm:ss or m:ss\): (\S+)", s)
    d["wall"] = m.group(1) if m else ""
    m = re.search(r"Maximum resident set size \(kbytes\): (\d+)", s)
    d["rss_gb"] = f"{int(m.group(1)) / 1048576:.2f}" if m else ""
    d["killed"] = "killed for memory" in s
    d["axioms"] = re.findall(r"depends on axioms: \[([^\]]*)\]", s.replace("\n", " "))
    return d


if __name__ == "__main__":
    names = sys.argv[1:]
    paths = [LOGS / f"{n}.log" for n in names] if names else sorted(LOGS.glob("*.log"))
    print("| log | exit | kernel pass, control | native interp. | elab | LCNF+IR | wall | peak GB | axioms |")
    print("|---|---|---|---|---|---|---|---|---|")
    for p in paths:
        if not p.exists():
            continue
        d = parse(p)
        ax = "; ".join(a.strip() for a in d["axioms"])
        print(f"| {d['name']} | {d['exit']}{' OOM' if d['killed'] else ''} | {', '.join(d['kernel'] or d['ring'])} "
              f"| {', '.join(d['interp'])} | {d['elab']} | {d['lcnf']}+{d['ir']} | {d['wall']} | {d['rss_gb']} | {ax} |")
