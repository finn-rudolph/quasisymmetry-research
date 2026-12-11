"""Read the emitted Lean polynomial tables and compare both substitutions over Q.

Run from the repository root with swarm/sw run X131 swarm/X131/staged_rows.py.
This is a diagnostic for the cluster job. The Lean theorems use kernel reduction.
"""
from pathlib import Path
from math import prod
import re

from flint import fmpq, fmpq_mpoly_ctx

data = Path("lean/QS/Data")
ctx = fmpq_mpoly_ctx.get([f"v{i}" for i in range(70)])
v = list(ctx.gens())
tokens = re.compile(r"\.[a-z]+|[A-Za-z][A-Za-z0-9]*|-?\d+(?:/\d+)?|[()]")

def read_expr(code, variables, previous):
    lex = tokens.findall(code)
    assert "".join(lex) == "".join(code.split())
    stream = iter(lex)

    def parse():
        head = next(stream)
        if head != "(":
            return previous[head] if head in previous else fmpq(head)
        op = next(stream)
        if op == ".var":
            value = variables[int(next(stream))]
        elif op == ".rat":
            assert next(stream) == "("
            value = fmpq(next(stream))
            assert next(stream) == ")"
        else:
            a = parse()
            if op == ".pow":
                value = a ** int(next(stream))
            elif op == ".add":
                value = a + parse()
            else:
                assert op == ".mul", op
                value = a * parse()
        assert next(stream) == ")"
        return value

    result = parse()
    assert next(stream, None) is None
    return result


def read_defs(name, variables):
    defs = {}
    for key, body in re.findall(r"^def (\w+) : Expr := (.*)$", (data/f"GermPole{name}.lean").read_text(), re.M):
        defs[key] = read_expr(body, variables, defs)
    assert defs
    return defs


def read_row(name):
    groups = {}
    src = (data/f"GermPole{name}.lean").read_text()
    for key, terms in re.findall(r"^def (\w+) : Terms := \[(.*?)\]\s*\n", src, re.M | re.S):
        total = ctx.constant(0)
        term = re.compile(r"\((-?[\d/]+), \[([\d, ]*)\]\)")
        assert not term.sub("", terms).strip(" ,\n\t")
        for q, indexes in term.findall(terms):
            total += fmpq(q) * prod(v[int(i)] for i in indexes.split(",") if i.strip())
        groups[key] = total
    ordering = re.findall(r"⟩, (row\w+Terms\d+)\)",src)
    assert set(ordering) == set(groups) and len(groups) == len(ordering)
    return sum(groups[k] for k in ordering)

for chart, eq in ("ZA", "ZB", "CB", "DB"):
    name = chart + eq
    t, x, l, p, dl = v[:5]
    c = {"Z": x/2-l/4+p/4-dl*t/8, "C": p, "D": x-l/2-p}[chart]
    twist = read_defs("Twist"+chart, v)
    jets = [twist[f"twist{chart}{side}{degree}"] for degree in range(1, 6) for side in "RS"]
    piece = [t, c, x-l/2-c, x-dl*t/2] + [v[4*(i+1)] for i in range(14)] + jets
    mixed = piece[:22] + v[64:70]
    source = [read_defs(f"SourceR{i}",mixed)[f"sourceR{i}"] for i in (1,2)]
    lhs = source[0] + (source[1] if eq == "A" else -source[1])
    mid = read_defs("Middle"+name,v)["middle"+name]
    assert lhs == mid, f"early {name}"
    rhs = read_row(name)
    end = read_defs("Middle"+name,v[:64]+piece[22:28])["middle"+name]
    assert end == rhs, f"late {name}"
    print(f"{name}: early {len(mid)} monomials, late {len(rhs)} monomials: PASS", flush=True)
