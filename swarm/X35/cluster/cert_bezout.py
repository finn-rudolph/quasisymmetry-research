"""Exact characteristic-zero Bezout producer and independent sparse verifier.

Local invocation MUST be through swarm/sw run X35. No solver result is a
certificate until verify_manifest() has multiplied the original generators
by all recorded rational multipliers and obtained exactly 1.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import gzip
import hashlib
import json
from math import isqrt
import os
from pathlib import Path
import re
import resource
import subprocess
import time

ROOT = Path("swarm/X35")
CHUNK = 1000000


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def validate_prime(prime: int):
    """Exact, CAS-independent validation for the supported 32-bit field path."""
    if type(prime) is not int or not 0 <= prime < 2**32:
        raise ValueError("Characteristic must be zero or a 32-bit prime")
    if prime == 0:
        return
    if prime < 2 or (prime != 2 and prime % 2 == 0):
        raise ValueError("Composite characteristic")
    for divisor in range(3, isqrt(prime)+1, 2):
        if prime % divisor == 0:
            raise ValueError("Composite characteristic")


def own_path(value: str | Path) -> Path:
    path = Path(value)
    if not path.resolve().is_relative_to(ROOT.resolve()):
        raise ValueError("Output must stay inside swarm/X35")
    return path


def parse_poly(expression: str, names: tuple[str, ...]) -> dict:
    """Parse only expanded rational polynomials, without eval/SymPy/FLINT."""
    expression = "".join(expression.split())
    if not expression:
        raise ValueError("Empty polynomial")
    result = {}
    pieces = re.findall(r"[+-]?[^+-]+", expression)
    if "".join(pieces) != expression:
        raise ValueError("Unsupported polynomial syntax")
    for term in pieces:
        sign = -1 if term.startswith("-") else 1
        term = term.lstrip("+-")
        coefficient = Fraction(sign)
        powers = [0] * len(names)
        for factor in term.split("*"):
            if re.fullmatch(r"\d+(?:/\d+)?", factor):
                coefficient *= Fraction(factor)
            else:
                match = re.fullmatch(r"([A-Za-z_][A-Za-z_0-9]*)(?:\^(\d+))?", factor)
                if not match or match.group(1) not in names:
                    raise ValueError("Unsupported factor: " + factor[:100])
                powers[names.index(match.group(1))] += int(match.group(2) or 1)
        key = tuple(powers)
        result[key] = result.get(key, Fraction(0)) + coefficient
        if not result[key]:
            del result[key]
    return result


def polynomial_text(poly: dict, names: tuple[str, ...]) -> str:
    parts = []
    for powers, coefficient in sorted(poly.items(), reverse=True):
        coefficient = Fraction(coefficient)
        term = str(coefficient.numerator)
        if coefficient.denominator != 1:
            term += "/" + str(coefficient.denominator)
        for name, power in zip(names, powers):
            if power:
                term += "*" + name + ("^" + str(power) if power != 1 else "")
        parts.append(term)
    return "+".join(parts).replace("+-", "-") or "0"


def read_input(path: Path):
    raw = path.read_bytes()
    lines = raw.decode().splitlines()
    names = tuple(name.strip() for name in lines[0].split(","))
    if len(set(names)) != len(names) or not all(re.fullmatch(r"[A-Za-z_][A-Za-z_0-9]*", v) for v in names):
        raise ValueError("Invalid names")
    if int(lines[1]) != 0:
        raise ValueError("A Q certificate requires a characteristic-zero input")
    texts = "".join(lines[2:]).strip().rstrip(",").split(",")
    polys = [parse_poly(s, names) for s in texts]
    if not polys:
        raise ValueError("No generators")
    return raw, names, polys


def export_job(source: Path, prefix: Path, method: str, order: str = "original", prime: int = 0,
               guard_power: int = 0):
    raw, names, polys = read_input(source)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    permutation = list(range(len(polys) - bool(guard_power)))
    if order == "degree":
        permutation.sort(key=lambda i: (max(map(sum, polys[i]), default=0), len(polys[i]), i))
    elif order != "original":
        raise ValueError(order)
    validate_prime(prime)
    if prime:
        reduced = []
        for poly in polys:
            reduced.append({m: c.numerator * pow(c.denominator, -1, prime) % prime
                            for m, c in poly.items() if c.numerator % prime})
    else:
        reduced = polys
    if guard_power:
        if not 1 <= guard_power <= 64:
            raise ValueError("Guard power must be in 1..64")
        zero = (0,) * len(names)
        if polys[-1].get(zero) != -1:
            raise ValueError("Last generator must be sat*g-1")
        guard = {}
        for powers, coefficient in reduced[-1].items():
            if powers == zero:
                continue
            if powers[0] != 1:
                raise ValueError("Last generator is not affine monomial in first variable")
            guard[powers[1:]] = coefficient
        if any(m[0] for poly in polys[:-1] for m in poly):
            raise ValueError("Nonsaturation generators involve first variable")
        smaller = [{m[1:]: c for m, c in poly.items()} for poly in reduced[:-1]]
        small_names = names[1:]
        body = 'system("--cpus",1);\nring rs=' + str(prime) + ',(' + ",".join(small_names) + '),dp;\nshort=0;\n'
        body += "ideal IS=" + ",\n".join(polynomial_text(smaller[i], small_names) for i in permutation) + ";\n"
        body += "poly guard=(" + polynomial_text(guard, small_names) + ");\n"
        body += "poly target=guard^" + str(guard_power) + ";\n"
        if method == "liftstd":
            body += "matrix C;ideal G=liftstd(IS,C);matrix V=lift(G,ideal(target));matrix U=C*V;\n"
        elif method == "lift":
            body += "matrix U=lift(IS,ideal(target));\n"
        else:
            raise ValueError(method)
        body += 'matrix VS=matrix(IS)*U;\nif(VS[1,1]!=target){print("GUARD_IDENTITY_FAILED");quit;}\n'
        body += 'ring r=' + str(prime) + ',(' + ",".join(names) + '),dp;\nshort=0;\n'
        body += "matrix Ufull=imap(rs,U);poly fullguard=imap(rs,guard);\n"
        body += f"matrix T[{len(polys)}][1];\nint t;for(t=1;t<{len(polys)};t++){{T[t,1]={names[0]}^{guard_power}*Ufull[t,1];}}\n"
        body += f"T[{len(polys)},1]=0;for(t=0;t<{guard_power};t++){{T[{len(polys)},1]=T[{len(polys)},1]-({names[0]}*fullguard)^t;}}\n"
        permutation.append(len(polys)-1)
        body += "ideal I=" + ",\n".join(polynomial_text(reduced[i], names) for i in permutation) + ";\n"
    else:
        body = 'system("--cpus",1);\nring r=' + str(prime) + ',(' + ",".join(names) + '),dp;\nshort=0;\n'
        body += "ideal I=" + ",\n".join(polynomial_text(reduced[i], names) for i in permutation) + ";\n"
        if method == "liftstd":
            body += 'matrix T; ideal G=liftstd(I,T);\nif(size(G)!=1 || G[1]!=1){print("NOT_UNIT_BASIS");quit;}\n'
        elif method == "lift":
            body += 'matrix T=lift(I,ideal(1));\n'
        else:
            raise ValueError(method)
    body += 'matrix V=matrix(I)*T;\nif(V[1,1]!=1){print("SINGULAR_IDENTITY_FAILED");quit;}\n'
    body += 'print("SINGULAR_IDENTITY_PASS");\nint i,j,n,k;string s;\n'
    body += ('for(i=1;i<=nrows(T);i++){s=string(T[i,1]);k=0;'
             f'for(j=1;j<=size(s);j=j+{CHUNK}){{n=size(s)-j+1;'
             f'if(n>{CHUNK}){{n={CHUNK};}}'
             f'write(":w {prefix}_m"+string(i)+"_part"+string(k)+".txt",s[j,n]);k++;}}'
             f'write(":w {prefix}_m"+string(i)+"_nparts.txt",string(k));}}\n'
             'print("ALL_MULTIPLIERS_WRITTEN");\nquit;\n')
    script = own_path(str(prefix) + ".sing")
    if len(body.encode()) >= 1900000:
        raise ValueError("Singular input artifact exceeds size bound")
    script.write_text(body)
    record = dict(source=str(source), source_sha256=sha(raw), names=names,
                  generator_count=len(polys), generator_terms=list(map(len, polys)),
                  method=method, order=order, permutation=permutation, prime=prime, guard_power=guard_power,
                  script=str(script), script_sha256=sha(body.encode()),
                  Q_unit_ideal_certified=False)
    own_path(str(prefix) + ".job.json").write_text(json.dumps(record, indent=2))
    return record


def chunks(prefix: Path, multiplier: int, value: str):
    entries = []
    for start in range(0, max(1, len(value)), CHUNK):
        data = gzip.compress(value[start:start+CHUNK].encode(), mtime=0)
        path = own_path(f"{prefix}_multiplier{multiplier}.part{len(entries)}.txt.gz")
        if len(data) >= 1900000:
            raise ValueError("Certificate chunk exceeds size bound")
        path.write_bytes(data)
        entries.append(dict(path=str(path), sha256=sha(data)))
    return entries


def collect(prefix: Path, record: dict):
    output = own_path(str(prefix) + ".txt").read_text()
    if "ALL_MULTIPLIERS_WRITTEN" not in output or "SINGULAR_IDENTITY_PASS" not in output:
        raise ValueError("Solver did not finish writing a complete certificate")
    manifest = dict(record)
    manifest["multipliers"] = [None] * record["generator_count"]
    for index in range(1, record["generator_count"] + 1):
        count = int(own_path(f"{prefix}_m{index}_nparts.txt").read_text().strip())
        if count <= 0:
            raise ValueError("Missing multiplier chunks")
        value = "".join(own_path(f"{prefix}_m{index}_part{k}.txt").read_text().removesuffix("\n")
                        for k in range(count))
        # Parse before accepting chunks; this also catches Singular errors.
        parsed = parse_poly(value, tuple(record["names"]))
        original_index = record["permutation"][index-1]
        manifest["multipliers"][original_index] = dict(terms=len(parsed), chunks=chunks(prefix, index, value))
    target = own_path(str(prefix) + ".certificate.json")
    target.write_text(json.dumps(manifest, indent=2))
    return target


def verify_manifest(path: Path, backend: str = "flint"):
    started = time.time()
    manifest = json.loads(path.read_text())
    validate_prime(manifest.get("prime", 0))
    raw, names, generators = read_input(Path(manifest["source"]))
    if sha(raw) != manifest["source_sha256"] or list(names) != manifest["names"]:
        raise ValueError("Certificate input mismatch")
    if len(generators) != len(manifest["multipliers"]) or len(generators) != manifest["generator_count"]:
        raise ValueError("Wrong multiplier count")
    multipliers = []
    for entry in manifest["multipliers"]:
        pieces = []
        for item in entry["chunks"]:
            data = own_path(item["path"]).read_bytes()
            if sha(data) != item["sha256"]:
                raise ValueError("Chunk hash mismatch")
            pieces.append(gzip.decompress(data).decode())
        multiplier = parse_poly("".join(pieces), names)
        if len(multiplier) != entry["terms"]:
            raise ValueError("Wrong multiplier support")
        multipliers.append(multiplier)
    prime = manifest.get("prime", 0)
    if backend == "fraction":
        total = {}
        for generator, multiplier in zip(generators, multipliers):
            for powers, coefficient in multiplier.items():
                for other, value in generator.items():
                    key = tuple(a+b for a, b in zip(powers, other))
                    total[key] = total.get(key, Fraction(0)) + coefficient*value
                    if not total[key]:
                        del total[key]
        if prime:
            total = {m: c.numerator*pow(c.denominator, -1, prime) % prime
                     for m, c in total.items() if c.numerator % prime}
        if total != {(0,) * len(names): Fraction(1)}:
            raise ValueError("EXACT_Q_IDENTITY_FAILED, residual support " + str(len(total)))
    elif backend == "flint":
        from flint import fmpq, fmpq_mpoly_ctx, nmod_mpoly_ctx
        if prime:
            ctx = nmod_mpoly_ctx.get(names, prime, ordering="degrevlex")
            def convert(poly):
                return ctx.from_dict({m: c.numerator*pow(c.denominator, -1, prime) % prime
                                      for m, c in poly.items() if c.numerator % prime})
        else:
            ctx = fmpq_mpoly_ctx.get(names, ordering="degrevlex")
            def convert(poly):
                return ctx.from_dict({m: fmpq(c.numerator, c.denominator) for m, c in poly.items()})
        total = ctx.constant(0)
        for generator, multiplier in zip(generators, multipliers):
            total += convert(generator)*convert(multiplier)
        if not total.is_one():
            raise ValueError("EXACT_Q_IDENTITY_FAILED, residual support " + str(len(total-1)))
    else:
        raise ValueError(backend)
    report = dict(Q_unit_ideal_certified=not bool(prime), modular_identity_verified=bool(prime),
                  prime=prime, backend=backend, source=manifest["source"],
                  source_sha256=manifest["source_sha256"], certificate=str(path),
                  certificate_sha256=sha(path.read_bytes()), verification_seconds=time.time()-started,
                  identity="sum_i h_i*f_i=1 over " + ("F_" + str(prime) if prime else "Q"),
                  multiplier_terms=list(map(len, multipliers)))
    own_path(str(path) + ".verified_" + backend + ".json").write_text(json.dumps(report, indent=2))
    print("EXACT_MODULAR_IDENTITY_PASS" if prime else "EXACT_Q_UNIT_IDEAL_PASS", json.dumps(report), flush=True)
    return report


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source", nargs="?", default="swarm/X30/runs/generic_h.ms")
    ap.add_argument("--prefix", default="swarm/X35/runs/cert_generic")
    ap.add_argument("--method", choices=["lift", "liftstd"], default="liftstd")
    ap.add_argument("--order", choices=["original", "degree"], default="original")
    ap.add_argument("--prime", type=int, default=0)
    ap.add_argument("--guard-power", type=int, default=0)
    ap.add_argument("--seconds", type=int, default=300)
    ap.add_argument("--export-only", action="store_true")
    ap.add_argument("--collect-only", action="store_true")
    ap.add_argument("--verify", metavar="CERTIFICATE_JSON")
    ap.add_argument("--backend", choices=["flint", "fraction"], default="flint")
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--negative-self-test", action="store_true")
    ap.add_argument("--guard-self-test", action="store_true")
    args = ap.parse_args()
    if args.verify:
        verify_manifest(own_path(args.verify), args.backend)
        return
    prefix = own_path(args.prefix)
    if args.self_test or args.negative_self_test or args.guard_self_test:
        suffix = "guard" if args.guard_self_test else "negative" if args.negative_self_test else "positive"
        if args.prime:
            suffix += "_p" + str(args.prime)
        prefix = ROOT / ("runs/cert_selftest_" + suffix)
        prefix.parent.mkdir(parents=True, exist_ok=True)
        source = ROOT / ("runs/cert_selftest_" + suffix + ".ms")
        if args.guard_self_test:
            source.write_text("sat,x\n0\nx^2,\nsat*x-1\n")
            args.guard_power = 2
        else:
            source.write_text("x,y\n0\nx^2+y,\ny\n" if args.negative_self_test else
                              "x,y\n0\nx^2+y,\ny,\nx^2+1\n")
        args.seconds = 15
    else:
        source = Path(args.source)
    if args.collect_only:
        record = json.loads(own_path(str(prefix) + ".job.json").read_text())
        verify_manifest(collect(prefix, record), args.backend)
        return
    record = export_job(source, prefix, args.method, args.order, args.prime, args.guard_power)
    print("EXACT_Q_JOB_EXPORTED", json.dumps(record), flush=True)
    if args.export_only:
        return
    if not 0 < args.seconds <= 43200:
        raise ValueError("Invalid timeout")
    def limits():
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
        resource.setrlimit(resource.RLIMIT_FSIZE, (1900000, 1900000))
    os.environ["TMPDIR"] = str(prefix.parent.resolve())
    started = time.time()
    with own_path(str(prefix) + ".txt").open("w") as output:
        try:
            rc = subprocess.run(["Singular", "-q", record["script"]], stdout=output,
                                stderr=subprocess.STDOUT, timeout=args.seconds,
                                preexec_fn=limits).returncode
        except subprocess.TimeoutExpired:
            rc = 124
    elapsed = time.time()-started
    status = dict(returncode=rc, seconds=elapsed, solver_seconds=elapsed, Q_unit_ideal_certified=False)
    if rc == 0:
        try:
            status.update(verify_manifest(collect(prefix, record), args.backend))
            if args.self_test or args.guard_self_test:
                verify_manifest(own_path(str(prefix) + ".certificate.json"), "fraction")
        except (ValueError, OSError) as error:
            status["failure"] = str(error)
    own_path(str(prefix) + ".status.json").write_text(json.dumps(status, indent=2))
    if args.negative_self_test:
        if rc != 0 or status["Q_unit_ideal_certified"] or "NOT_UNIT_BASIS" not in own_path(str(prefix) + ".txt").read_text():
            raise ValueError("Negative smoke test failed")
        print("NEGATIVE_SMOKE_TEST_PASS", flush=True)
    print(json.dumps(status), flush=True)


if __name__ == "__main__":
    main()
