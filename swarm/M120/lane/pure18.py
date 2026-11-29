"""M120: the pure-degree statement on a line, mod p (CLAIM level), and the sizes of its Macaulay matrix.

Truncated Groebner basis (Singular, degree bound D) of the homogeneous line ideal I^h (hgb.ring_and_polys); tests
whether the targets lie in I^h_D; writes the leading monomials to OUT (one per line) and prints, per parity of the
z-reflection (s, i_k, b_k, t_k odd), the number of monomials of degree D, of standard monomials, and hence
dim I^h_D mod p.

Usage: swarm/sw run M120 swarm/M120/lane/pure18.py B1:B0 D OUT --targets "k^11*s^5*r2" [--prime P]
"""
import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hgb  # noqa: E402
from qslib import singular  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("which"); ap.add_argument("D", type=int); ap.add_argument("out")
ap.add_argument("--targets", required=True); ap.add_argument("--prime", type=int, default=2147483629)
ap.add_argument("--timeout", type=float, default=3300); ap.add_argument("--mem", type=float, default=2.5)
args = ap.parse_args()
names, w, polys = hgb.ring_and_polys(args.which)
P, D = args.prime, args.D
gens = [hgb.txt(f, names, P) for f in polys]
script = [f"ring r = {P}, ({','.join(names)}), wp({','.join(map(str, w))}); short = 0;",
          "ideal I = " + ",\n".join(gens) + ";", "ideal T = " + args.targets + "; int i;",
          f"degBound = {D}; ideal G = std(I); degBound = 0;",
          'print("SIZE " + string(size(G)));',
          'for (i = 1; i <= ncols(T); i++) { print("TARGET " + string(T[i]) + " in the ideal: " + string(reduce(T[i], G) == 0)); }',
          f'for (i = 1; i <= ncols(G); i++) {{ if (deg(G[i]) <= {D}) {{ print("LM " + string(leadmonom(G[i]))); }} }}']
run = singular.run("\n".join(script), timeout=args.timeout, max_rss_gb=args.mem)
print(f"{args.which} D = {D} p = {P}: {run.summary()}")
if not run.ok:
    print("NOT OK:", run.reason); sys.exit(3)
idx = {n: i for i, n in enumerate(names)}
lms = []
for ln in run.output.splitlines():
    if ln.startswith(("SIZE", "TARGET")):
        print(ln)
    elif ln.startswith("LM "):
        e = [0] * len(names)
        for t in ln[3:].split("*"):
            m = re.fullmatch(r"(\w+?)(?:\^(\d+))?", t)
            e[idx[m.group(1)]] = int(m.group(2) or 1)
        lms.append(tuple(e))
Path(args.out).write_text("\n".join(",".join(map(str, e)) for e in lms) + "\n")
odd = [1 if (n in ("s", "b", "g") or n[0] in "ibt") else 0 for n in names]
n = len(names)
by_var = [[l for l in lms if l[i] > 0 and all(x == 0 for x in l[:i])] for i in range(n)]   # first variable of each lm
cnt = {0: [0, 0], 1: [0, 0]}


def standard(m):
    for l in lms:
        if all(a >= b for a, b in zip(m, l)):
            return False
    return True


def rec(i, left, cur, alive):
    """alive: leading monomials not yet excluded (their exponents on the variables < i are <= those of cur)."""
    if i == n:
        if left == 0:
            par = sum(a * b for a, b in zip(cur, odd)) % 2
            cnt[par][0] += 1
            if not any(True for l in alive):
                cnt[par][1] += 1
        return
    k = 0
    while k * w[i] <= left:
        nxt = [l for l in alive if l[i] <= k]
        cur.append(k)
        # prune: if some alive lm has all remaining exponents zero, every completion is non-standard
        dead = any(all(x == 0 for x in l[i + 1:]) for l in nxt)
        if dead:
            # count the completions without enumerating standard ones
            for par, c in count_rest(i + 1, left - k * w[i], sum(a * b for a, b in zip(cur, odd)) % 2).items():
                cnt[par][0] += c
        else:
            rec(i + 1, left - k * w[i], cur, nxt)
        cur.pop()
        k += 1


memo = {}


def count_rest(i, left, par):
    """Number of monomials in the variables i.. of degree `left`, by total parity."""
    key = (i, left)
    if key not in memo:
        if i == n:
            memo[key] = (1 if left == 0 else 0, 0)
        else:
            a = [0, 0]
            k = 0
            while k * w[i] <= left:
                e, o = count_rest_raw(i + 1, left - k * w[i])
                if (k * odd[i]) % 2:
                    e, o = o, e
                a[0] += e; a[1] += o
                k += 1
            memo[key] = tuple(a)
    e, o = memo[key]
    return {par: e, 1 - par: o}


def count_rest_raw(i, left):
    d = count_rest(i, left, 0)
    return d[0], d[1]


rec(0, D, [], lms)
for par in (0, 1):
    tot, std = cnt[par]
    print(f"parity {par}: {tot} monomials of degree {D}, {std} standard, dim I_D = {tot - std}")
