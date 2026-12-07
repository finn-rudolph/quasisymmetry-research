#!/usr/bin/env python3
"""Referee of M155: compare check.py's equations (dumped at an 'open' step, M155_DUMP) with my engine's.
usage: compare_dump.py CERT.json fin_or_fe_json [fe]
The certificate's steps are replaced by one 'open' step; check.py (the lane's; env M155_CHECK) is run with M155_DUMP.
Names: C3 = -Du, Cv = -Dv (scale -1), W11 = De; for fe: name[m*] <-> lead, name[rho] <-> var
(amplitudes AA, UU, WW <-> AX, AL, AW)."""
import json, os, re, subprocess, sys, tempfile
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq
sys.path.insert(0, str(Path(__file__).resolve().parent))
from engine import parse_terms

CHECK = Path(os.environ.get("M155_CHECK", Path(__file__).resolve().parent.parent / "check.py"))
MAP = {"C3": ("Du", -1), "Cv": ("Dv", -1), "W11": ("De", 1)}
REN = {"AA": "AX", "UU": "AL", "WW": "AW"}


def to_poly(ctx, s, ren=None):
    g = dict(zip(ctx.names(), ctx.gens()))
    out = ctx.constant(0)
    for co, mono in parse_terms(s) if s.strip() not in ("0", "") else []:
        t = ctx.constant(fmpq(co.numerator, co.denominator))
        for v, e in mono.items():
            t = t * g[(ren or {}).get(v, v)] ** e
        out = out + t
    return out


def main(cert, mine, fe=False, letters=None):
    c = json.loads(Path(cert).read_text())
    c["input"]["dir"] = str((Path(cert).parent / c["input"]["dir"]).resolve())
    c["steps"] = [{"op": "open", "scope": "referee dump"}]
    tmp = Path(tempfile.mkdtemp(prefix="m155ref_"))
    p = tmp / "c.json"
    p.write_text(json.dumps(c))
    dump = tmp / "dump.json"
    env = dict(os.environ, M155_DUMP=str(dump))
    r = subprocess.run([sys.executable, str(CHECK), str(p)], capture_output=True, text=True, env=env)
    assert dump.exists(), r.stdout[-2000:] + r.stderr[-2000:]
    d = json.loads(dump.read_text())
    m = json.loads(Path(mine).read_text())
    if letters:     # my coefficient letters x, l, w -> the certificate's (e.g. X, M, W)
        mx = dict(zip("xlw", letters))
        m["eqs"] = {k: re.sub(r"\b([xlw])(\d+)\b", lambda q: mx[q.group(1)] + q.group(2), v)
                    for k, v in m["eqs"].items()}
    names = sorted(set(d["vars"]) | set(REN.values()) | {"AX", "AL", "AW"})
    ctx = fmpq_mpoly_ctx.get(tuple(names), "degrevlex")
    n_ok = n_bad = 0
    for k, s in d["eqs"].items():
        nm, _, idx = k.partition("[")
        idx = idx[:-1]
        mn, sc = MAP.get(nm, (nm, 1))
        A = to_poly(ctx, s, REN)
        if fe:
            ent = m[mn]
            B = to_poly(ctx, ent["var"] if idx == "rho" else ent["lead"]) * sc
            if idx != "rho":
                assert int(idx) == ent["mstar"], (k, ent["mstar"])
        else:
            B = to_poly(ctx, m["eqs"][f"{mn}[{idx}]"]) * sc
        if A == B:
            n_ok += 1
        else:
            n_bad += 1
            print("DIFFERENT:", k, str(A)[:150], "|", str(B)[:150])
    print(f"{Path(cert).name}: {n_ok} equations equal, {n_bad} different (checker's dump vs my engine)")
    return n_bad == 0


if __name__ == "__main__":
    a = sys.argv[1:]
    ok = main(a[0], a[1], len(a) > 2 and a[2] == "fe", a[3] if len(a) > 3 else None)
    sys.exit(0 if ok else 1)
