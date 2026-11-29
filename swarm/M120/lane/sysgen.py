"""M120: build and cache the stage-15 (ii-a) systems of the astra-AX exporter (swarm/M112/astra/verify.py, sha256 pinned).

raw29(): the 29 selected coefficients at a = 0 (s0 = 0), b and g symbolic, as {group: [str]} and the variable names.
Cached in swarm/M120/scratch/lane/raw29.json (regenerable; about 60 s); a copy is committed as
lane/raw29.json (sha256 RAW29_SHA256), used when the cache is absent, so that no Singular is needed.

Usage: swarm/sw run M120 swarm/M120/lane/sysgen.py
"""
import hashlib
import json
import re
import sys
from fractions import Fraction
from itertools import chain
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ASTRA = ROOT / "swarm/M112/astra"
SCR = ROOT / "swarm/M120/scratch/lane"
PINS = {"generic.py": "992c36cec345bf7db9a95fd84485a48c2d1a38fdb3fdcf23e57cd46bd1601bee",
        "verify.py": "396f5e055438d8d172cf61d98641d2de91bcd49c66ad2d0775db435cecd8b12c"}
for name, h in PINS.items():
    if hashlib.sha256((ASTRA / name).read_bytes()).hexdigest() != h:
        print(f"sha256 mismatch for {name}"); sys.exit(3)
sys.path.insert(0, str(ASTRA))
import verify  # noqa: E402

RAW29_SHA256 = "48762baaeebabbfb2e789bfb78b744cdeae77309c32645f7d52f8bb7cf2f6487"


def raw29(fixed=None, tag="raw29"):
    """The 29 selected equations (strings), grouped; fixed: dict of substitutions (a = 0 always)."""
    SCR.mkdir(parents=True, exist_ok=True)
    cache = SCR / f"{tag}.json"
    pinned = Path(__file__).resolve().parent / "raw29.json"      # the exporter's output, committed (RAW29_SHA256)
    if tag == "raw29" and not fixed and not cache.exists() and pinned.exists():
        if hashlib.sha256(pinned.read_bytes()).hexdigest() != RAW29_SHA256:
            print("sha256 mismatch for lane/raw29.json"); sys.exit(3)
        cache = pinned
    if cache.exists():
        d = json.loads(cache.read_text())
        return {int(k): v for k, v in d["groups"].items()}, d["names"]
    fx = {"a": 0}
    fx.update(fixed or {})
    groups = verify.equations(6, fx)
    raw = list(chain.from_iterable(groups.values()))
    names = sorted(set(re.findall(r"\b[a-z]\w*", " ".join(raw))))
    cache.write_text(json.dumps({"groups": groups, "names": names}))
    return groups, names


def parse(poly, names):
    return verify.parse_polynomial(poly, names)


if __name__ == "__main__":
    groups, names = raw29()
    print("names", names)
    for d, eqs in groups.items():
        for e in eqs:
            f = parse(e, names)
            vs = sorted({names[i] for m in f for i, x in enumerate(m) if x})
            print(d, len(f), "terms; deg", max(sum(m) for m in f), "; vars", " ".join(vs))
