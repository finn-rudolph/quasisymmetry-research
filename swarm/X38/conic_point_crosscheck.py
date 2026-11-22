# Last updated 2026-11-21 18:56 by X38 (Codex, conic-route collaborator)
"""Independent point certificate check; invoke only through swarm/sw run X38.

No conic generator, qslib writer, or qslib runner is imported. Evaluate the
pinned stage11 source coefficients directly, use Singular's native weighted
order, and check its lift identity both in Singular and with Python integers.
This checks individual points and the independent writer/solver path; it does
not independently export the original jet equations or decide the whole conic.
"""
import argparse
import datetime
import hashlib
import json
from pathlib import Path
import pickle
import subprocess
import time


SOURCES = {
    2147483647: (
        'swarm/X38/work/core11.pkl',
        '4673274155b817d5ffec29101310dcf8d06cf90e58052a3b2002bef3083e62bd'),
    2147483629: (
        'swarm/X38/work/core11_p2.pkl',
        'da4f8c1ef378c8abe55b3e0eab0711ad8e9f3ae11a97f976850b5aa5a3995059'),
}
JETS = ('s1v', 'nr2', 'nr3', 'ni2', 'ni3')
WEIGHTS = (2, 1, 3, 2, 5)
LIMIT_BYTES = 2 * 1024 * 1024


def emit(label, **data):
    print(label, json.dumps(data, sort_keys=True), flush=True)


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def specialize(P):
    source, expected = SOURCES[P]
    assert digest(source) == expected, 'source hash mismatch'
    with open(source, 'rb') as stream:
        data = pickle.load(stream)
    assert int(data['p']) == P
    assert data['params'] == ['t', 'u', 'v']
    assert data['names'] == list(JETS) + ['t', 'u', 'v']
    assert int(data['meta']['L']) == 11
    assert tuple(data['meta']['exprs']) == ('t', 'u', 'v')
    assert len(data['polys']) == 52
    if P == 2147483647:
        h, g, s = 3, 1266654004, 748658343
        point_kind = 'actual rational residual point'
    else:
        h, g, s = 3, 11, (-689 * pow(528, -1, P)) % P
        point_kind = 'conic sample; not asserted to be a cover hole'
    assert h * g * s % P != 0
    assert (48 * g * s - (g - 24) * (g + 42)) % P == 0

    # Evaluate every original monomial directly. No rational parameterization,
    # denominator clearing, or Kummer substitution enters this exporter.
    rows = []
    for polynomial in data['polys']:
        result = {}
        for exponents, coefficient in polynomial.items():
            ex = tuple(map(int, exponents))
            assert len(ex) == 8 and min(ex) >= 0
            scalar = int(coefficient) % P
            for value, power in zip((h, g, s), ex[5:]):
                scalar = scalar * pow(value, power, P) % P
            result[ex[:5]] = (result.get(ex[:5], 0) + scalar) % P
        rows.append({ex: c for ex, c in result.items() if c})

    guard_values = []
    for guard in data['guards']:
        value = 0
        for exponents, coefficient in guard.items():
            ex = tuple(map(int, exponents))
            assert len(ex) == 8 and all(e == 0 for e in ex[:5])
            term = int(coefficient) % P
            for parameter, power in zip((h, g, s), ex[5:]):
                term = term * pow(parameter, power, P) % P
            value = (value + term) % P
        assert value != 0, 'elimination pivot guard vanishes at point'
        guard_values.append(value)
    emit('POINT_SOURCE', P=P, source=source, source_sha256=expected,
         point=[h, g, s], point_kind=point_kind, source_rows=len(rows),
         nonzero_rows=sum(bool(row) for row in rows),
         weights=WEIGHTS, guard_values=guard_values,
         guard_product=h * g * s % P)
    return rows


def singular_polynomial(row):
    terms = []
    for exponents in sorted(row, reverse=True):
        factors = [str(row[exponents])]
        for variable, power in zip(JETS, exponents):
            if power:
                factors.append(variable if power == 1 else '%s^%d' % (variable, power))
        terms.append('*'.join(factors))
    return '+'.join(terms) or '0'


def script_text(rows, P):
    stamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
    statements = [
        '// Last updated %s by X38 (Codex)' % stamp,
        'ring r=%d,(%s),wp(%s);' % (P, ','.join(JETS), ','.join(map(str, WEIGHTS))),
        'option(redSB);',
        'print("X38_CHARACTERISTIC "+string(char(basering)));',
    ]
    for index, row in enumerate(rows):
        statements.append('poly f%d=%s;' % (index, singular_polynomial(row)))
    statements.extend([
        'ideal I=' + ','.join('f%d' % i for i in range(len(rows))) + ';',
        'matrix T=lift(I,ideal(1));',
        'print("X38_LIFT_ROWS "+string(nrows(T)));',
        'print("X38_LIFT_COLUMNS "+string(ncols(T)));',
        'int i; poly q; poly acc=0;',
        'for(i=1;i<=nrows(T);i++){acc=acc+I[i]*T[i,1];}',
        'print("X38_IDENTITY "+string(acc));',
        'if(acc!=1){print("X38_IDENTITY_FAILURE");quit;}',
        'for(i=1;i<=nrows(T);i++){q=T[i,1];while(q!=0){',
        'print("X38_CF "+string(i)+"|"+string(leadcoef(q))+"|"+string(leadexp(q)));',
        'q=q-lead(q);}}',
        'print("X38_END");quit;',
    ])
    return '\n'.join(statements) + '\n'


def verify_cofactors(output, rows, P):
    lines = [line.strip() for line in output.splitlines()]
    errors = [line[:240] for line in lines if line.startswith('?')]
    assert not errors, ('Singular reported an error', errors[:4])
    assert lines.count('X38_CHARACTERISTIC %d' % P) == 1
    assert lines.count('X38_IDENTITY 1') == 1
    assert lines.count('X38_END') == 1
    assert lines.count('X38_LIFT_COLUMNS 1') == 1
    shape = [int(line.split()[-1]) for line in lines if line.startswith('X38_LIFT_ROWS ')]
    assert len(shape) == 1 and 0 < shape[0] <= len(rows)
    assert all(not row for row in rows[shape[0]:]), 'missing nonzero trailing row'
    cofactors = [{} for row in rows]
    for line in lines:
        if not line.startswith('X38_CF '):
            continue
        index, coefficient, monomial = line[7:].split('|')
        index = int(index) - 1
        ex = tuple(int(e.strip()) for e in monomial.split(','))
        assert 0 <= index < shape[0] and len(ex) == 5 and min(ex) >= 0
        assert ex not in cofactors[index], 'duplicate cofactor term'
        c = int(coefficient) % P
        assert c != 0
        cofactors[index][ex] = c
    # Independent exact dictionary multiplication against all52 original point
    # rows, including zero cofactors. This does not trust Singular's CHECK text.
    total = {}
    products = 0
    for row, cofactor in zip(rows, cofactors):
        for e, a in row.items():
            for f, b in cofactor.items():
                ex = tuple(x + y for x, y in zip(e, f))
                total[ex] = (total.get(ex, 0) + a * b) % P
                products += 1
    total = {ex: c for ex, c in total.items() if c}
    assert total == {(0, 0, 0, 0, 0): 1}, 'independent cofactor product is not1'
    return sum(map(len, cofactors)), products


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('prime', type=int, choices=tuple(SOURCES))
    parser.add_argument('--seconds', type=float, default=60)
    parser.add_argument('--prefix')
    args = parser.parse_args()
    assert 0 < args.seconds <= 60
    prefix = Path(args.prefix or 'swarm/X38/work/conic_point_%d' % args.prime).resolve()
    allowed = (Path('swarm/X38/work').resolve(), Path('swarm/X38/runs').resolve())
    assert any(prefix.is_relative_to(path) for path in allowed), 'output outside X38 work/runs'
    prefix.parent.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    rows = specialize(args.prime)
    script = Path(str(prefix) + '.sing')
    output = Path(str(prefix) + '.singular.txt')
    text = script_text(rows, args.prime)
    assert len(text.encode()) < LIMIT_BYTES, 'script exceeds2MiB'
    script.write_text(text)
    # File redirection preserves the full solver transcript without filling the
    # parent stdout. subprocess.run kills and reaps Singular on timeout.
    try:
        with output.open('w') as stream:
            result = subprocess.run(['Singular', '-q', '--no-warn', str(script)],
                stdout=stream, stderr=subprocess.STDOUT, text=True, timeout=args.seconds)
    except subprocess.TimeoutExpired:
        emit('POINT_NO_ANSWER', P=args.prime, reason='Singular timeout',
             seconds=time.monotonic()-start, full_output=str(output))
        raise SystemExit(2)
    assert result.returncode == 0, ('Singular return code', result.returncode)
    assert output.stat().st_size < LIMIT_BYTES, 'full solver transcript exceeds2MiB'
    transcript=output.read_text()
    count, products = verify_cofactors(transcript, rows, args.prime)
    # A valid-looking transcript with one faulty cofactor must fail the Python
    # product check even though its Singular IDENTITY line still says1.
    lines=transcript.splitlines()
    changed=False
    for i,line in enumerate(lines):
        if not line.startswith('X38_CF '):continue
        index,coefficient,monomial=line[7:].split('|')
        if not rows[int(index)-1]:continue
        c=int(coefficient)%args.prime
        bad=(c+1)%args.prime or 1
        assert bad!=c
        lines[i]='X38_CF '+index+'|'+str(bad)+'|'+monomial
        changed=True
        break
    assert changed
    try:
        verify_cofactors('\n'.join(lines),rows,args.prime)
    except AssertionError as error:
        assert str(error)=='independent cofactor product is not1',str(error)
        emit('POINT_FAULT_REJECTED',P=args.prime,fault='one nonzero cofactor coefficient changed')
    else:
        raise AssertionError('cofactor fault escaped independent product check')
    emit('POINT_IDENTITY_PASS', P=args.prime, identity=1, source_rows=len(rows),
         independent_integer_product=True, cofactor_terms=count, term_products=products,
         seconds=time.monotonic()-start, script=str(script), script_sha256=digest(script),
         full_output=str(output), output_sha256=digest(output),
         scope='one point; independent specialization/writer/solver, shared pinned stage11 source')


if __name__ == '__main__':
    try:
        main()
    except (AssertionError, OSError, ValueError, KeyError, TypeError) as error:
        emit('POINT_SAFETY_FAILURE', error_type=type(error).__name__, detail=str(error)[:700])
        raise SystemExit(2)
