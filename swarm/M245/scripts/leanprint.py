"""M245: print simp-normal forms of coefficient goals from Lean (scratch file), parse `⊢ RHS = 0`."""
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
LP = ROOT / "lean-pressure"

HEADER = """module

{imports}

open QS.Pressure QS.RankOne QS.RankDisk QS.RankRows

set_option linter.unusedSimpArgs false
set_option pp.deepTerms true
set_option pp.maxSteps 100000000
set_option maxHeartbeats 4000000 -- scratch printing only
set_option maxRecDepth 20000 -- scratch printing only (deep simp terms at degree four)

variable {{d : Data}}

"""


def run(imports, examples, name="M245"):
    """examples: list of (key, text of one `example`, ending in `trace_state; sorry`).
    Returns (goals {key: rhs}, errors [(key, msg)], raw output)."""
    body = HEADER.format(imports="\n".join(f"import {m}" for m in imports))
    starts = {}
    for key, text in examples:
        line = body.count("\n") + 1
        starts[line] = key
        body += text.rstrip() + "\n\n"
    path = LP / "scratch" / f"{name}.lean"
    path.write_text(body)
    res = subprocess.run([str(ROOT / "swarm/sw"), "lean-pressure", "M245", "lake", "lean", f"scratch/{name}.lean"],
                         cwd=LP, capture_output=True, text=True)
    out = res.stdout + res.stderr
    lines = out.splitlines()
    goals, errors = {}, []
    buf = None
    tag = f"scratch/{name}.lean:"
    sorted_starts = sorted(starts)

    def key_of(n):
        k = None
        for s in sorted_starts:
            if s <= n:
                k = starts[s]
        return k
    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("⊢ "):
            blk = [ln[2:]]
            i += 1
            while i < len(lines) and lines[i].startswith(" "):
                blk.append(lines[i].strip())
                i += 1
            buf = " ".join(s.strip() for s in blk)
            continue
        m = re.search(re.escape(tag) + r"(\d+):(\d+): (warning|error): (.*)", ln)
        if m:
            n = int(m.group(1))
            if m.group(3) == "warning" and "declaration uses `sorry`" in m.group(4) and n in starts:
                if buf is not None:
                    mm = re.fullmatch(r"(.*?)\s*=\s*0", buf)
                    goals[starts[n]] = mm.group(1) if mm else buf
                buf = None
            elif m.group(3) == "error":
                msg = [m.group(4)]
                j = i + 1
                while j < len(lines) and not lines[j].startswith("/") and j < i + 40:
                    msg.append(lines[j])
                    j += 1
                errors.append((key_of(n), "\n".join(msg)))
        i += 1
    return goals, errors, out
