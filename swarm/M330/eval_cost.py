"""M330: count the elementary operations of `QS.Products.checkProducts` on the 19π evaluator tables, to see whether
the final reduction `redP` (insertion of each term, from the right, into the reduced accumulator) or the products
dominate. Reads QS/Data/ConicFifthSlots{Full,Half}.lean; emulates prodO (right fold of mulP), the merged unreduced
sum, and redP's insertion positions. A cost model only (term operations), not a timing.

  swarm/sw run M330 swarm/M330/eval_cost.py
"""
import bisect
import re
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / 'lean-pressure/QS/Data'
TERM = re.compile(r'\(Int\.(ofNat|negSucc) \(nat_lit (\d+)\), nat_lit (\d+)\)')


def poly(text):
    return {int(m): (int(c) if s == 'ofNat' else -int(c) - 1) for s, c, m in TERM.findall(text)}


def digits(m):
    return [m // 256 ** j % 256 for j in range(6)]


def red(m):
    e = digits(m)
    a, w = min(e[0], e[1]), min(e[2], e[3])
    e[0] -= a; e[1] -= a; e[2] -= w; e[3] -= w
    return sum(z * 256 ** j for j, z in enumerate(e))


def mul(p, q):
    out = {}
    for m, a in p.items():
        for n, b in q.items():
            out[m + n] = out.get(m + n, 0) + a * b
    return {k: v for k, v in out.items() if v}, len(p) * len(q)


def check(products, target):
    """(mult ops, unreduced sum terms, redP insertion steps, reduced terms) for checkProducts products target."""
    ops, total = 0, {}
    for factors in products:
        acc = {0: 1}
        for f in reversed(factors):
            acc, k = mul(f, acc)
            ops += k
        for m, z in acc.items():
            total[m] = total.get(m, 0) + z
    for m, z in target.items():
        total[m] = total.get(m, 0) - z
    terms = sorted((m, z) for m, z in total.items() if z)
    # redP = List.rec [] (fun t _ r => addAux (t.1, redCode t.2) id r): insert from the last term to the first
    acc, steps = [], 0
    for m, z in reversed(terms):
        c = red(m)
        i = bisect.bisect_left(acc, c)
        steps += i + 1
        if i < len(acc) and acc[i] == c:
            pass
        else:
            acc.insert(i, c)
    return ops, len(terms), steps, len(acc)


def grouped_ops(prods):
    """Mult ops if, within a slot, the products are grouped greedily by a shared fac: x·(Σ c_t·rest_t) costs the
    inner products plus one multiplication by x (the estimate of a 'product of sums' checker)."""
    ops = 0
    todo = [(fs[0], fs[1:]) for fs in prods]          # (constant c, facs as (name, poly))
    while todo:
        count = {}
        for _, rest in todo:
            for nm in {nm for nm, _ in rest}:
                count[nm] = count.get(nm, 0) + 1
        # ties broken by name, so that the estimate does not depend on string hashing
        best = max(sorted(count), key=count.get) if count else None
        if best is None or count[best] < 2:
            for c, rest in todo:
                acc = {0: 1}
                for _, f in reversed(rest):
                    acc, k = mul(f, acc)
                    ops += k
                ops += len(acc) * len(c)
            break
        grp = [(c, rest) for c, rest in todo if best in {nm for nm, _ in rest}]
        todo = [(c, rest) for c, rest in todo if best not in {nm for nm, _ in rest}]
        inner, x = {}, None
        for c, rest in grp:
            i = next(k for k, (nm, _) in enumerate(rest) if nm == best)
            x = rest[i][1]
            acc = dict(c)
            ops += len(c)
            for _, f in reversed(rest[:i] + rest[i + 1:]):
                acc, k = mul(f, acc)
                ops += k
            for m, z in acc.items():
                inner[m] = inner.get(m, 0) + z
        inner = {m: z for m, z in inner.items() if z}
        ops += len(x) * len(inner)
    return ops


def main(name):
    text = (DATA / f'ConicFifthSlots{name}.lean').read_text()
    facs = {f'fac{j}': poly(b) for j, b in re.findall(r'^def fac(\d+) : CPoly := (\[.*\])$', text, re.M)}
    slots = {j: poly(b) for j, b in re.findall(r'^def slot(\d+) : CPoly := (\[.*\])$', text, re.M)}
    wts = {j: poly(b) for j, b in re.findall(r'^def wt(\d+) : CPoly := (\[.*\])$', text, re.M)}
    tot = [0, 0, 0, 0]
    for j, body in re.findall(r'^def prods(\d+) : List \(List CPoly\) := \[\n(.*?)\]\ntheorem', text, re.M | re.S):
        prods, named = [], []
        for row in re.findall(r'^\s*\[(.*)\],?$', body, re.M):
            lead = re.match(r'\[(.*?)\]', row)
            names = re.findall(r'fac\d+', row[lead.end():])
            prods.append([poly(lead.group(0))] + [facs[x] for x in names])
            named.append([poly(lead.group(0))] + [(x, facs[x]) for x in names])
        ops, n, steps, m = check(prods, slots[j])
        tot[0] += ops; tot[1] += n; tot[2] += steps
        tot[3] += grouped_ops(named)
    print(f'{name} slot checks: mult ops {tot[0]}, unreduced terms {tot[1]}, redP insertion steps {tot[2]}; '
          f'grouped by shared factors: mult ops {tot[3]} ({tot[3] / tot[0]:.2f} of the current)')
    ops, n, steps, m = check([[wts[j], slots[j]] for j in sorted(wts, key=int)], {})
    print(f'{name} contract (target omitted): mult ops {ops}, unreduced terms {n}, redP insertion steps {steps}, '
          f'reduced terms {m}')


if __name__ == '__main__':
    for name in sys.argv[1:] or ['Full', 'Half']:
        main(name)
