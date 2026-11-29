"""M120: how large are the coefficients of the reduced truncated Groebner basis over Q?  (Modular images, CRT.)

Runs lane/exact_chain.modp_script for N primes on the generators in GENS (default: the 29 polynomials on a line or
universal), combines by CRT and reports the least number of primes at which the rational reconstruction of every
coefficient is stable, and the largest numerator / denominator in bits.

Usage: swarm/sw run M120 swarm/M120/lane/heights.py {B1:B0|univ} D NPRIMES [--gens FILE] [--jobs J] [--out FILE]
"""
import argparse
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from math import isqrt
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import exact_chain as ec  # noqa: E402
import hgb  # noqa: E402
from qslib import singular  # noqa: E402

TERM = re.compile(r"[+-]?[^+-]+")


def parse(line):
    """{monomial string: int coefficient} of a Singular polynomial with integer coefficients (short = 0)."""
    out = {}
    for t in TERM.findall(line.replace(" ", "")):
        sign = -1 if t[0] == "-" else 1
        t = t.lstrip("+-")
        m = re.match(r"\d+", t)
        if m:
            c = int(m.group(0)); mono = t[m.end():].lstrip("*") or "1"
        else:
            c = 1; mono = t
        out[mono] = sign * c
    return out


def ratrec(a, N):
    a %= N
    if a == 0:
        return 0, 1
    bound = isqrt(N // 2)
    r0, r1, s0, s1 = N, a, 0, 1
    while r1 > bound:
        q = r0 // r1
        r0, r1, s0, s1 = r1, r0 - q * r1, s1, s0 - q * s1
    if s1 == 0 or abs(s1) > bound:
        return None
    if s1 < 0:
        r1, s1 = -r1, -s1
    return r1, s1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("which"); ap.add_argument("D", type=int); ap.add_argument("nprimes", type=int)
    ap.add_argument("--gens", default=None); ap.add_argument("--jobs", type=int, default=7)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    names, w, polys = hgb.ring_and_polys(args.which)
    gens = ([l for l in Path(args.gens).read_text().splitlines() if l.strip()] if args.gens
            else [hgb.txt(f, names, 0) for f in polys])
    primes = ec.primes_below(2147483647, args.nprimes)

    def one(p):
        r = singular.run(ec.modp_script(names, w, gens, args.D, p), timeout=3300, max_rss_gb=2.5)
        if not r.ok:
            raise RuntimeError(r.reason)
        return [parse(l[3:]) for l in r.output.splitlines() if l.startswith("GB ")]

    with ThreadPoolExecutor(args.jobs) as ex:
        bases = list(ex.map(one, primes))
    n = len(bases[0])
    assert all(len(b) == n for b in bases), "bases of different size"
    print(f"{args.which} D = {args.D}: {n} elements, {sum(map(len, bases[0]))} terms, {len(primes)} primes", flush=True)
    # incremental CRT per coefficient
    keys = [(i, m) for i in range(n) for m in bases[0][i]]
    val = [bases[0][i][m] % primes[0] for i, m in keys]
    N = primes[0]
    prev = [None] * len(keys)
    stable_at = [None] * len(keys)
    for k in range(1, len(primes)):
        p = primes[k]
        inv = pow(N, -1, p)
        for j, (i, m) in enumerate(keys):
            a = bases[k][i].get(m, 0) % p
            val[j] = val[j] + N * ((a - val[j]) * inv % p)
        N *= p
        for j in range(len(keys)):
            if stable_at[j] is not None and prev[j] is not None:
                r = prev[j]
                if (r[0] - val[j] * r[1]) % N == 0:
                    continue
                stable_at[j] = None
            r = ratrec(val[j], N)
            if r is not None and r == prev[j]:
                stable_at[j] = k
            prev[j] = r
    unstable = sum(1 for s in stable_at if s is None)
    done = [s for s in stable_at if s is not None]
    bits = max((max(abs(r[0]).bit_length(), r[1].bit_length()) for r, s in zip(prev, stable_at) if s is not None), default=0)
    print(f"coefficients: {len(keys)}; not stable with {len(primes)} primes: {unstable}; stable ones needed at most "
          f"{max(done, default=0) + 1} primes; largest stable numerator/denominator: {bits} bits", flush=True)
    if args.out and not unstable:
        with open(args.out, "w") as fh:
            fh.write(",".join(names) + "\n" + ",".join(map(str, w)) + "\n")
            for i in range(n):
                terms = []
                for m in bases[0][i]:
                    num, den = prev[keys.index((i, m))] if False else (None, None)
                fh.write("")
