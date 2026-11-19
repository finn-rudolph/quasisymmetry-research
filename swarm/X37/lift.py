# Last updated 2026-11-18 23:13 by X37
"""Build or verify a rational Nullstellensatz certificate on a localized axis chart."""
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
from generate import build, parameters
from parity import simplify
sys.set_int_max_str_digits(0)  # exact, locally generated rational coefficients


def generators(level, free_nr3, parity=False, h_only=False, first=None, imag=None):
    with contextlib.redirect_stdout(io.StringIO()):
        if first or imag:
            assert not (free_nr3 or parity or h_only)
            line = first or imag
            form = ("imag_h" if line in ("g6","plane") else "imag") if imag else ("ratio_h" if line=="g6" else "chart")
            raw,names,rows,_ = build(line,level,0,form)
            jets = dict(zip(names,raw.gens()))
            h,g = parameters(line,raw,jets)
            raw_guard = jets["s1v"]*(16*h+g) if imag else jets["nr2"]
            if line=="diag" or form.endswith("_h"):
                raw_guard *= h
            if line in ("hzero","plane"):
                raw_guard *= g
            used = [n for i,n in enumerate(names) if raw_guard.degrees()[i] or any(f.degrees()[i] for _,_,f in rows)]
        else:
            used, rows = system_on_diagonal(not free_nr3,level)
    if parity:
        used, rows, scaling = simplify(used,rows)
        print("Parity sign, B-power and N-power",scaling,"row terms/degrees",
              [(len(f),int(f.total_degree())) for _,_,f in rows],flush=True)
    ctx = fmpq_mpoly_ctx.get(used+["tt"],Ordering.degrevlex)
    out = {}
    for st,label,f in rows:
        den = math.lcm(*(int(c.q) for c in f.coeffs()))
        out[label] = (f*den).project_to_context(ctx)
    gen = dict(zip(ctx.names(),ctx.gens()))
    if first or imag:
        guard = raw_guard.project_to_context(ctx)
        print("Second chart" if imag else "First chart",line,"stage",level,"variables",used,"rows",len(rows),"guard",guard,flush=True)
    else:
        guard = gen["H" if parity else "h0"]
        if not h_only:
            guard *= gen["B" if parity else "s1v"]
    out["guard"] = guard*gen["tt"]-1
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


def pack(certificate):
    """Store one denominator for all terms; hexadecimal integers avoid a decimal conversion on replay."""
    all_terms = {}
    den = 1
    for lab, terms in certificate["multipliers"].items():
        parsed = []
        for mon, c in terms:
            n, sep, d = c.partition("/")
            d = int(d) if sep else 1
            den = math.lcm(den,d)
            parsed.append((mon,int(n),d))
        all_terms[lab] = parsed
    c = dict(certificate)
    c["den_hex"] = format(den,"x")
    c["multipliers"] = {lab:[[mon,format(n*(den//d),"x")] for mon,n,d in terms]
                        for lab,terms in all_terms.items()}
    return lzma.compress(json.dumps(c,separators=(",",":")).encode())


def unpack(data):
    c = json.loads(lzma.decompress(data))
    if "den_hex" in c:
        den = int(c.pop("den_hex"),16)
        c["multipliers"] = {lab:[[mon,f"{int(n,16)}/{den}"] for mon,n in terms]
                            for lab,terms in c["multipliers"].items()}
    return c


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--level", type=int, choices=[8,9,10,11], default=10)
    charts = ap.add_mutually_exclusive_group()
    charts.add_argument("--first",choices=["point","diag","g6"],help="use the r2-inverted first chart")
    charts.add_argument("--imag",choices=["point0","hzero","g6","plane"],help="test r2=0, y2 nonzero on the selected locus")
    ap.add_argument("--free-nr3", action="store_true")
    ap.add_argument("--parity", action="store_true")
    ap.add_argument("--h-only", action="store_true")
    ap.add_argument("--name", required=True)
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--check-only",action="store_true",help="verify the regenerated identity without archiving it")
    ap.add_argument("--seconds", type=int, default=100)
    ap.add_argument("--omit-vars", nargs="*", default=[])
    a = ap.parse_args()
    store = RUNS/(a.name+".certificate.json.xz")
    if a.verify:
        c = unpack(store.read_bytes())
        ctx, rows = generators(c["level"], c["free_nr3"],c["parity"],c["h_only"],c.get("first"),c.get("imag"))
        check(ctx,rows,c)
        raise SystemExit
    ctx, rows = generators(a.level,a.free_nr3,a.parity,a.h_only,a.first,a.imag)
    labels = sorted((lab for lab,f in rows.items() if lab!="guard" and
                     all(not f.degrees()[ctx.names().index(v)] for v in a.omit_vars)),
                    key=lambda lab:(rows[lab].total_degree(), len(rows[lab]),lab)) + ["guard"]
    script = "ring r=0,("+",".join(ctx.names())+"),dp;\n"
    script += "ideal I=" + ",\n".join(str(rows[lab]) for lab in labels) + ";\n"
    script += """
ideal G=std(I); if(reduce(1,G)!=0){print("X37_OTHER");quit;}
print("X37_UNIT_GB");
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
        try:
            result = subprocess.run(["Singular","-q",str(sing)],stdout=fp,stderr=subprocess.STDOUT,
                                    timeout=a.seconds,preexec_fn=limit)
        except subprocess.TimeoutExpired:
            print(f"NO ANSWER: Singular exceeded {a.seconds} s.",flush=True)
            if "X37_UNIT_GB" in log.read_text(errors="replace").splitlines():
                print("The rational basis was unit; no checked multipliers at cutoff.",flush=True)
            raise SystemExit(1)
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
    cert = dict(level=a.level,free_nr3=a.free_nr3,parity=a.parity,h_only=a.h_only,first=a.first,imag=a.imag,
                variables=ctx.names(),multipliers=terms)
    check(ctx,rows,cert)
    if a.check_only:
        print("Regenerated on demand; the smaller stage-9 certificate is archived.")
        raise SystemExit
    encoded = pack(cert)
    if len(encoded)>1900000:
        print("Verified identity exceeds archive size; regenerate with --check-only.")
        raise SystemExit
    store.write_bytes(encoded)
    print("Stored", len(encoded), "compressed bytes")
