# Last updated 2026-11-27 03:55 by X47
"""Check which base coordinates can have a univariate annihilator of h^3 in HSTRICT3."""
import argparse
import re
from pathlib import Path

VARIABLES = ('x', 'w', 'a', 's', 'z', 'iv', 'h')
TERM = re.compile(r'[0-9]+((?:\*(?:iv|[xwaszh])(?:\^[0-9]+)?)*)')
FACTOR = re.compile(r'\*(iv|[xwaszh])(?:\^([0-9]+))?')
CANDIDATE = re.compile(r'(?:^|\+)[0-9]+((?:\*[szh](?:\^[0-9]+)?)*)' r'(?=\+|$)')

def monomial(text):
    factors = {name: int(power or 1) for name, power in FACTOR.findall(text)}
    return tuple(factors.get(name, 0) for name in VARIABLES)

def order(mon):
    return sum(mon), tuple(-e for e in reversed(mon))

def run(path):
    checks = {'z': [], 's': [], 's,z': []}
    count = 0
    with Path(path).open() as source:
        for line in source:
            if line.startswith('#'):
                if line.startswith('#variable order:'):
                    assert tuple(line.split(':', 1)[1].replace(',', '').split()) == VARIABLES
                if line.startswith('#monomial order:'):
                    assert line.split(':', 1)[1].strip() == 'graded reverse lexicographical'
                continue
            body = line.strip().strip('[],')
            if not body:
                continue
            count += 1
            first = TERM.match(body)
            assert first and (first.end() == len(body) or body[first.end()] == '+')
            first_mon = monomial(first.group(1))
            for match in CANDIDATE.finditer(body):
                mon = monomial(match.group(1))
                if mon[-1] > 3 or order(mon) < order(first_mon):
                    continue
                # This term is at least as large as the first listed term.
                # The exact solver lists all leading monomials first.
                assert mon == first_mon
                for name in checks:
                    kept = set(name.split(',')) | {'h'}
                    if all(n in kept or not e for n, e in zip(VARIABLES, mon)):
                        checks[name].append(match.group(1))
    assert count == 565
    print('checked basis elements',count,flush=True)
    for name, values in checks.items():
        print('base coordinate(s)',name,'possible divisors of base monomials times h^3',values,flush=True)
    assert not checks['s'] and not checks['z']
    print('Ann(h^3) intersects neither F_p[s] nor F_p[z] nontrivially',flush=True)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('basis')
    run(parser.parse_args().basis)
