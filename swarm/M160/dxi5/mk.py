"""Assemble a Singular script from head.sing and a body: P_CHAR, CONSTS (14 profile constants, order dl,hF,hFF,hFFF,
hFFFF,omF,omG,lFF,lFG,lGG,mFFF,mFFG,mFGG,mGGG) substituted; run fail-closed via qslib. Usage: mk.py BODY CHAR SEED
[timeout] [key=value ...] [@NAME=text ...]  (key=value: override a constant, e.g. hF=0; @NAME=text: replace the
placeholder NAME in the body)."""
import random
import sys
from pathlib import Path
from qslib import singular

HERE = Path(__file__).resolve().parent
NAMES = "dl hF hFF hFFF hFFFF omF omG lFF lFG lGG mFFF mFFG mFGG mGGG".split()
body, char, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
timeout = int(sys.argv[4]) if len(sys.argv) > 4 else 600
over = dict(a.split("=", 1) for a in sys.argv[5:] if not a.startswith("@"))
subs = dict(a[1:].split("=", 1) for a in sys.argv[5:] if a.startswith("@"))   # @NAME=text: body placeholders
rnd = random.Random(seed)
vals = {n: str(rnd.randint(-30, 30) or 1) for n in NAMES}
vals.update(over)
print("constants:", vals, flush=True)
head = (HERE/"head.sing").read_text().replace("P_CHAR", str(char)).replace("CONSTS", ",".join(vals[n] for n in NAMES))
src = (HERE/body).read_text().replace("P_CHAR", str(char)).replace('< "HEAD";', head)
for k, v in subs.items():
    src = src.replace(k, v)
res = singular.run(src, timeout=timeout, max_rss_gb=1.6, cores="8-11")
print(res.summary())
print(res.output)
if not res.ok:
    print("FAILED", res.reason, res.error_lines[:5])
    raise SystemExit(3)
