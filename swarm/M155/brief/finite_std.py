"""Decide the finite coefficient system of curve_i.py --finite (M155 brief writer, first test): Singular std over Q
(or mod p with 'modp') of the equations plus dl*dli - 1.  Usage: finite_std.py EQS.txt [modp] [timeout_s]"""
import re
import sys
from pathlib import Path
from qslib.singular import run, emit

lines = [l for l in Path(sys.argv[1]).read_text().splitlines() if "::" in l]
eqs = [l.split("::", 1)[1].strip() for l in lines]
names = sorted(set(re.findall(r"[A-Za-z][A-Za-z0-9]*", " ".join(eqs))))
names = [n for n in names if n != "dli"] + ["dli"]
char = "32003" if "modp" in sys.argv else "0"
tmo = int(sys.argv[-1]) if sys.argv[-1].isdigit() else 600
script = f"""
ring r = {char}, ({",".join(names)}), dp;
ideal I = {",".join(eqs)}, dl*dli-1;
option(redSB);
int t0 = timer;
ideal S = std(I);
{emit("size", "size(S)")}
{emit("dim", "dim(S)")}
string head = string(S[1]);
{emit("first", "head")}
"""
r = run(script, timeout=tmo, max_rss_gb=2.5)
print(f"{len(eqs)} equations, {len(names)} variables, char {char}: ok {r.ok} ({r.reason}), {r.seconds:.1f} s, "
      f"peak rss {r.peak_rss_kb} kB")
if r.ok:
    for k, v in r.values.items():
        print(f"== {k}: {v[:500]}")
else:
    print(r.errors[-1500:])
    sys.exit(3)
