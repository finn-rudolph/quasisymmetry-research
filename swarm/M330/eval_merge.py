"""M330: a finer cost model of `QS.Products.prodO` on the 19π evaluator tables than eval_cost.py's term
multiplications. `mulP q p` (QS/Lib/CertCheck.lean) builds one shifted copy of `p` per term of `q`
(|q|·|p| steps) and adds the copies by `sumAll`, rounds of `pairUp` whose `addP` merges cost about |a| + |b|
steps each. So the cost depends on which operand is outer and on the order of the factors. Variants:

  current   prodO as is: from the right, `mulP factor acc`, starting from acc = [(1, 0)]
  shorter   the same with the shorter operand outer (as `QS.PressureInput.mulPair` does)
  sorted    `shorter`, with the factors of each product multiplied from the shortest to the longest

A cost model only (list steps), not a timing.

  swarm/sw run M330 swarm/M330/eval_merge.py
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from eval_cost import DATA, poly  # noqa: E402


def add(a, b):
    out = dict(a)
    for m, z in b.items():
        out[m] = out.get(m, 0) + z
    return {m: z for m, z in out.items() if z}


def mulP(q, p):
    """(q·p, steps) for `mulP q p`: |q| shifted copies of p, then sumAll by rounds of pairUp. MERGES counts the
    merge steps alone (the shifts, |q|·|p|, are the same for `current` and `shorter`, which keep the order)."""
    global MERGES
    steps = len(q) * len(p)
    ps = [{m + n: a * b for n, b in p.items()} for m, a in q.items()]
    while len(ps) > 1:
        nxt = []
        for i in range(0, len(ps) - 1, 2):
            steps += len(ps[i]) + len(ps[i + 1])
            MERGES += len(ps[i]) + len(ps[i + 1])
            nxt.append(add(ps[i], ps[i + 1]))
        if len(ps) % 2:
            nxt.append(ps[-1])
        ps = nxt
    return (ps[0] if ps else {}), steps


MERGES = 0


def prod_cost(factors, variant):
    """Steps of the product of `factors` (constant first, as in the tables) under `variant`."""
    c, facs = factors[0], factors[1:]
    if variant == 'sorted':
        facs = sorted(facs, key=len, reverse=True)       # the right fold multiplies the last (shortest) first
    seq = [c] + facs
    acc, steps = {0: 1}, 0
    for f in reversed(seq):
        if variant == 'current' or len(f) <= len(acc):
            acc, k = mulP(f, acc)
        else:
            acc, k = mulP(acc, f)
        steps += k
    return steps


def main(name):
    text = (DATA / f'ConicFifthSlots{name}.lean').read_text()
    facs = {f'fac{j}': poly(b) for j, b in re.findall(r'^def fac(\d+) : CPoly := (\[.*\])$', text, re.M)}
    global MERGES
    tot = {'current': 0, 'shorter': 0, 'sorted': 0}
    merges = dict.fromkeys(tot, 0)
    for _, body in re.findall(r'^def prods(\d+) : List \(List CPoly\) := \[\n(.*?)\]\ntheorem', text, re.M | re.S):
        for row in re.findall(r'^\s*\[(.*)\],?$', body, re.M):
            lead = re.match(r'\[(.*?)\]', row)
            prod = [poly(lead.group(0))] + [facs[x] for x in re.findall(r'fac\d+', row[lead.end():])]
            for v in tot:
                MERGES = 0
                tot[v] += prod_cost(prod, v)
                merges[v] += MERGES
    cur = tot['current']
    print(f'{name} slot products, list steps: ' +
          ', '.join(f'{v} {s} ({s / cur:.2f})' for v, s in tot.items()))
    print(f'{name} of which merge steps: ' + ', '.join(f'{v} {s}' for v, s in merges.items()) +
          f'; saved by shorter: {merges["current"] - merges["shorter"]}')


if __name__ == '__main__':
    for name in sys.argv[1:] or ['Full', 'Half']:
        main(name)
