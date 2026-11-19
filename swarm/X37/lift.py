# Last updated 2026-11-18 21:57 by X37
"""Build or verify a rational Nullstellensatz certificate on the diagonal second chart."""
import argparse
import contextlib
import io
import json
import lzma
import math
import re
import resource
import subprocess
import sys
from pathlib import Path

from flint import fmpq, fmpq_mpoly_ctx, Ordering
from conditional import system_on_diagonal, RUNS
sys.set_int_max_str_digits(0)  # exact, locally generated rational coefficients


def generators(level, free_nr3):
    with contextlib.redirect_stdout(io.StringIO()):
        used, rows = system_on_diagonal(not free_nr3,level)
    ctx = fmpq_mpoly_ctx.get(used+["tt"],Ordering.degrevlex)
    out = {}
    for st,label,f in rows:
        den = math.lcm(*(int(c.q) for c in f.coeffs()))
        out[label] = (f*den).project_to_context(ctx)
    gen = dict(zip(ctx.names(),ctx.gens()))
    out["guard"] = gen["h0"]*gen["s1v"]*gen["tt"]-1
    return ctx,out


def check(ctx, rows, certificate):
    total = ctx.constant(0)
    assert tuple(certificate["variables"]) == ctx.names()
    for label,terms in certificate["multipliers"].items():
        poly = ctx.from_dict({tuple(exps):fmpq(*map(int,c.split("/"))) for exps,c in terms})
        total += rows[label]*poly
    assert total == ctx.constant(1)
    print("Exact rational identity verified in FLINT;", len(certificate["multipliers"]),
          "nonzero multipliers,", sum(map(len,certificate["multipliers"].values())), "terms.", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--level", type=int, choices=[8,9,10], default=10)
    ap.add_argument("--free-nr3", action="store_true")
    ap.add_argument("--name", required=True)
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--seconds", type=int, default=100)
    ap.add_argument("--omit-vars", nargs="*", default=[])
    a = ap.parse_args()
    store = RUNS/(a.name+".certificate.json.xz")
    if a.verify:
        c = json.loads(lzma.decompress(store.read_bytes()))
        ctx, rows = generators(c["level"], c["free_nr3"])
        check(ctx,rows,c)
        raise SystemExit
    ctx, rows = generators(a.level,a.free_nr3)
    labels = sorted((lab for lab,f in rows.items() if lab!="guard" and
                     all(not f.degrees()[ctx.names().index(v)] for v in a.omit_vars)),
                    key=lambda lab:(rows[lab].total_degree(), len(rows[lab]),lab)) + ["guard"]
    script = "ring r=0,("+",".join(ctx.names())+"),dp;\n"
    script += "ideal I=" + ",\n".join(str(rows[lab]) for lab in labels) + ";\n"
    script += """
ideal G=std(I); if(reduce(1,G)!=0){print("X37_OTHER");quit;}
matrix C=lift(I,ideal(1)); int i; poly accum=0; poly q;
for (i=1;i<=size(I);i++){accum=accum+I[i]*C[i,1];}
if(accum!=1){print("X37_BAD");quit;}
print("X37_START");
for (i=1;i<=size(I);i++){
  q=C[i,1];
  while(q!=0){print(string(i)+"|"+string(leadcoef(q))+"|"+string(leadexp(q)));q=q-lead(q);}
}
print("X37_END");quit;
"""
    sing = RUNS/(a.name+".sing")
    log = RUNS/(a.name+".lift.log")
    sing.write_text(script)
    def limit():
        resource.setrlimit(resource.RLIMIT_FSIZE,(12*2**20,12*2**20))
    with log.open("w") as fp:
        result = subprocess.run(["Singular","-q",str(sing)],stdout=fp,stderr=subprocess.STDOUT,
                                timeout=a.seconds,preexec_fn=limit)
    lines = log.read_text().splitlines()
    failures = [line[:200] for line in lines if line.lstrip().startswith("?")]
    assert result.returncode == 0 and not failures, (result.returncode, failures[:5])
    if "X37_OTHER" in lines:
        print("Selected rational subsystem is non-unit", flush=True)
        raise SystemExit
    assert lines.count("X37_START")==lines.count("X37_END")==1
    terms = {}
    for line in lines[lines.index("X37_START")+1:lines.index("X37_END")]:
        k,c,exps = line.split("|")
        terms.setdefault(labels[int(k)-1],[]).append([list(map(int,exps.split(","))),c])
    cert = dict(level=a.level,free_nr3=a.free_nr3,variables=ctx.names(),multipliers=terms)
    check(ctx,rows,cert)
    encoded = lzma.compress(json.dumps(cert,separators=(",",":")).encode())
    if len(encoded)>1900000:
        raise ValueError("certificate too large to archive")
    store.write_bytes(encoded)
    print("Stored", store.name, len(encoded), "bytes")
