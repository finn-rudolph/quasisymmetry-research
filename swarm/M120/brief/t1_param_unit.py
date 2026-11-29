"""M120 brief writer, first test: is M112's stage-15 (ii-a) system unit mod p with a parameter as an unknown?

M112 (astra-AX) certifies the (ii-a) first target at stage 15 by a Macaulay rank over Q(rho, gamma), which leaves an
implicit exceptional set Z' (where the rank drops). What decides (ii-a) for this subsystem is not Z' but the set
E = {(rho, gamma): some complex jet of the subsystem has (r2, t2j1) != 0}, which lies inside Z'. This test asks msolve,
mod 65521 and 65519, whether E meets a region, by treating rho = p and/or gamma = g as unknowns (guards p, g: the
experiment's elimination divides only by monomials in rho gamma), Rabinowitsch target r2, then t2j1:

  A       the experiment's 17 scaled polynomials in r2, r3, t2j1, b2..b5 (generic.coefficient_system('ii-a')), with p and
          g as unknowns: the whole region rho gamma != 0;
  p=VAL   the same on the line rho = VAL, gamma unknown;  g=VAL  on the line gamma = VAL, rho unknown;
  B       the plane h0 = 0 (b = 0), the 29 unscaled selected equations, g unknown, no linear elimination
          (superseded by t1b_h0zero.py --scaled).

`[1]` means: mod p, the target vanishes on every complex jet of the subsystem over every point of the region with
rho gamma != 0 (a CLAIM). Not unit: E (mod p) meets the region. Uses the copies in swarm/M112/astra/ (sha256 checked
against swarm/M112/astra/SHA256SUMS.txt below). The 17 polynomials are cached in swarm/M120/scratch/brief_out/.

Usage: swarm/sw run M120 swarm/M120/brief/t1_param_unit.py {A|B|p=VAL|g=VAL} [timeout_s] [threads]
Logs: swarm/M120/brief/out_t1_*.txt (A and B were killed by the 3 GB cap: not results).
"""
import hashlib
import re
import sys
import time
from itertools import chain
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ASTRA = ROOT / "swarm/M112/astra"
OUT = ROOT / "swarm/M120/scratch/brief_out"  # regenerable inputs, cached system (git-ignored)

PINS = {"generic.py": "992c36cec345bf7db9a95fd84485a48c2d1a38fdb3fdcf23e57cd46bd1601bee",
        "verify.py": "396f5e055438d8d172cf61d98641d2de91bcd49c66ad2d0775db435cecd8b12c"}
for name, h in PINS.items():
    if hashlib.sha256((ASTRA / name).read_bytes()).hexdigest() != h:
        print(f"sha256 mismatch for {name}"); sys.exit(3)
sys.path.insert(0, str(ASTRA))
import generic  # noqa: E402
import verify  # noqa: E402
from qslib import msolve  # noqa: E402

PRIMES = (65521, 65519)


def system_A():
    import json
    from fractions import Fraction
    cache = OUT / "systemA.json"
    if cache.exists():
        data = json.loads(cache.read_text())
        polys = [{tuple(m): Fraction(c) for m, c in f} for f in data["polys"]]
        print(f"  A from cache {cache} (sha256 {hashlib.sha256(cache.read_bytes()).hexdigest()[:16]})", flush=True)
        return polys, data["names"], ["p", "g"]
    system, params, variables = generic.coefficient_system("ii-a")
    names = list(variables) + list(params)          # r2 r3 t2j1 b2 b3 b4 b5 p g
    polys = []
    for f in system:
        d = {}
        for ve, pd in f.items():
            for pe, c in pd.items():
                d[tuple(ve) + tuple(pe)] = d.get(tuple(ve) + tuple(pe), 0) + c
        polys.append({m: c for m, c in d.items() if c})
    nv = len(variables)
    for i, f in enumerate(polys):
        dv = max(sum(m[:nv]) for m in f)
        dp = max(sum(m[nv:]) for m in f)
        print(f"  A poly {i}: {len(f)} terms, degree {dv} in unknowns, {dp} in (p, g)", flush=True)
    cache.write_text(json.dumps({"names": names,
                                 "polys": [[[list(m), str(c)] for m, c in f.items()] for f in polys]}))
    return polys, names, ["p", "g"]


def system_B():
    groups = verify.equations(6, {"a": 0, "b": 0})
    raw = list(chain.from_iterable(groups.values()))
    names = sorted(set(re.findall(r"\b[a-z]\w*", " ".join(raw))))
    polys = [verify.parse_polynomial(f, names) for f in raw]
    polys = [f for f in polys if f]
    print(f"  B: {len(polys)} equations in {len(names)} unknowns {names}", flush=True)
    return polys, names, ["g"]


def restrict(polys, names, fix, value):
    """Substitute names[fix] = value (a Fraction) and drop that variable."""
    from fractions import Fraction
    value = Fraction(value)
    out = []
    for f in polys:
        d = {}
        for m, c in f.items():
            k = m[:fix] + m[fix + 1:]
            d[k] = d.get(k, 0) + c * value ** m[fix]
        d = {m: c for m, c in d.items() if c}
        if d:
            out.append(d)
    return out, names[:fix] + names[fix + 1:]


def main():
    which = sys.argv[1]
    timeout = float(sys.argv[2]) if len(sys.argv) > 2 else 900
    threads = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    OUT.mkdir(exist_ok=True)
    t0 = time.time()
    if which == "B":
        polys, names, guard_names = system_B()
    else:
        polys, names, guard_names = system_A()
        if which != "A":                       # a line: "p=1" fixes rho, "g=3" fixes gamma
            var, val = which.split("=")
            polys, names = restrict(polys, names, names.index(var), val)
            guard_names = [v for v in guard_names if v != var]
            which = f"A_{var}{val.replace('/', 'o')}"
    print(f"system {which}: {len(polys)} polynomials, variables {names}, built in {time.time() - t0:.0f} s",
          flush=True)
    idx = {v: i for i, v in enumerate(names)}
    unit = lambda v: {tuple(int(j == idx[v]) for j in range(len(names))): 1}
    guards = [unit(v) for v in guard_names]
    for target in ("r2", "t2j1"):
        for p in PRIMES:
            path = OUT / f"{which}_{target}_p{p}.ms"
            info = msolve.write_input(path, polys, p, names, guards=guards, target=unit(target))
            run = msolve.run_msolve(path, timeout=timeout, mode="g2", threads=threads)
            ans = run.answer
            if not ans.ok:
                verdict = f"NO ANSWER ({ans.reason})"
            elif ans.is_unit:
                verdict = "UNIT"
            else:
                verdict = f"NOT UNIT ({len(ans.basis)} elements)"
            print(f"{which} target {target} p {p}: {info.n_polys} polys, {len(info.variables)} vars; {verdict}; "
                  f"{run.summary()}", flush=True)


if __name__ == "__main__":
    main()
