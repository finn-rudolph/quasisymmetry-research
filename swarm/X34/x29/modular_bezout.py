"""Recover a rational Bezout identity from independently checked modular lifts.

Run only through swarm/sw run X34. Singular jobs are sequential and
bounded. A finite-field identity or a CRT candidate is NEVER accepted as
a characteristic-zero certificate without exact flint verification.
"""
import argparse
from fractions import Fraction
import gzip
import hashlib
import json
from math import gcd, isqrt
import os
from pathlib import Path
import re
import resource
import subprocess
import sys
import time

from flint import fmpq, fmpq_mpoly, fmpq_mpoly_ctx, fmpz, nmod_mpoly, nmod_mpoly_ctx

sys.path.insert(0, 'swarm/X13')
from artifacts import equations, read_json

OUT = Path('swarm/X34/x29/crt')
CHUNK = 1400000


def rational_reconstruct(residue, modulus):
    """Unique symmetric-bound rational reconstruction, or None.

    A returned a/b satisfies 2*max(|a|,b)^2 < modulus, gcd(a,b)=1,
    b>0 and a == residue*b (mod modulus). Exact final identity checking
    remains mandatory even when every coefficient reconstructs.
    """
    residue %= modulus
    if residue == 0:
        return fmpq(0)
    bound = isqrt((modulus-1)//2)
    r0, r1, t0, t1 = modulus, residue, 0, 1
    while abs(r1) > bound:
        quotient = r0//r1
        r0, r1 = r1, r0-quotient*r1
        t0, t1 = t1, t0-quotient*t1
    if not t1 or abs(t1) > bound or gcd(r1, t1) != 1:
        return None
    if (r1-residue*t1) % modulus:
        return None
    if t1 < 0:
        r1, t1 = -r1, -t1
    return fmpq(r1, t1)


def crt_merge(old, modulus, new, prime):
    """Coefficientwise CRT, interpreting absent support coefficients as zero."""
    inverse = pow(modulus, -1, prime)
    merged = []
    support_changes = 0
    for previous, current in zip(old, new):
        support_changes += len(set(previous) ^ set(current))
        result = {}
        for monomial in set(previous) | set(current):
            residue = previous.get(monomial, 0)
            value = residue+modulus*(((current.get(monomial, 0)-residue) % prime)*inverse % prime)
            if value:
                result[monomial] = value
        merged.append(result)
    return merged, modulus*prime, support_changes


def write_chunks(stem, text):
    paths = []
    for offset in range(0, max(1, len(text)), CHUNK):
        path = Path(f'{stem}.part{len(paths)}.txt.gz')
        data = gzip.compress(text[offset:offset+CHUNK].encode(), mtime=0)
        assert len(data) < 1900000
        path.write_bytes(data)
        paths.append(str(path))
    return paths


def read_chunks(paths):
    return ''.join(gzip.decompress(Path(p).read_bytes()).decode() for p in paths)


def modular_polynomials(qpolys, names, prime):
    C = nmod_mpoly_ctx.get(names, prime, ordering='degrevlex')
    out = []
    for f in qpolys:
        data = {}
        for monomial, coefficient in f.to_dict().items():
            numerator, denominator = int(coefficient.numerator), int(coefficient.denominator)
            value = numerator*pow(denominator, -1, prime) % prime
            if value:
                data[monomial] = value
        out.append(C.from_dict(data))
    return C, out


def verify_modular(paths, polys, C):
    total = C.constant(0)
    multipliers = []
    for files, f in zip(paths, polys):
        h = nmod_mpoly(read_chunks(files), C)
        multipliers.append(h)
        total += h*f
    assert len(paths) == len(polys)
    assert total.is_one(), 'Modular lift did not verify exactly'
    return multipliers


def generate_modular_lift(qpolys, names, prime, stem, seconds, input_hash, reuse=True,
                          allow_generate=True, method='lift'):
    C, polys = modular_polynomials(qpolys, names, prime)
    manifest_path = Path(f'{stem}_p{prime}.json')
    if reuse and manifest_path.exists():
        manifest = json.loads(manifest_path.read_text())
        if manifest.get('verified_modular_identity') and manifest.get('input_sha256') == input_hash:
            multipliers = verify_modular(manifest['multipliers'], polys, C)
            return multipliers, dict(prime=prime, reused=True, verified=True,
                                     terms=sum(len(h) for h in multipliers))
    if not allow_generate:
        return None, dict(prime=prime, verified=False,
                          failure='No matching verified saved modular certificate; solver disabled')
    prefix = f'{stem}_p{prime}'
    # Singular emits bounded raw string chunks; Python subsequently verifies
    # and compresses them. The completion counts distinguish partial output.
    for path in OUT.glob(Path(prefix).name+'_m*_part*.txt'):
        path.unlink()
    for path in OUT.glob(Path(prefix).name+'_m*_nparts.txt'):
        path.unlink()
    body = f'ring r={prime},('+','.join(names)+'),dp;\nshort=0;\n'
    body += 'ideal I='+',\n'.join(map(str, polys))+';\n'
    if method == 'liftstd':
        body += 'matrix T; ideal G=liftstd(I,T);\n'
        body += 'if(size(G)!=1 || G[1]!=1){print("NOT_UNIT_BASIS");quit;}\n'
    else:
        assert method == 'lift'
        body += 'matrix T=lift(I,ideal(1));\n'
    body += 'print("LIFT_RETURNED");\n'
    body += 'int i,j,n,k;string s;\n'
    body += ('for(i=1;i<=nrows(T);i++){s=string(T[i,1]);k=0;'
             f'for(j=1;j<=size(s);j=j+{CHUNK}){{n=size(s)-j+1;'
             f'if(n>{CHUNK}){{n={CHUNK};}}'
             'write("'+prefix+'_m"+string(i)+"_part"+string(k)+".txt",s[j,n]);k++;}'
             'write("'+prefix+'_m"+string(i)+"_nparts.txt",string(k));}\n'
             'print("ALL_MULTIPLIERS_WRITTEN");\nquit;\n')
    descriptors = ()
    if len(body) < 1700000:
        source = prefix+'.sing'
        Path(source).write_text(body)
    else:
        fd = os.memfd_create('X29_modular_bezout_input')
        os.write(fd, body.encode())
        os.lseek(fd, 0, 0)
        source, descriptors = f'/proc/self/fd/{fd}', (fd,)

    def limits():
        resource.setrlimit(resource.RLIMIT_FSIZE, (1900000, 1900000))
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))

    started = time.time()
    with open(prefix+'.txt', 'w') as log:
        try:
            rc = subprocess.run(['Singular', '-q', source], stdout=log, stderr=subprocess.STDOUT,
                                timeout=seconds, pass_fds=descriptors,
                                preexec_fn=limits).returncode
        except subprocess.TimeoutExpired:
            rc = 124
    for fd in descriptors:
        os.close(fd)
    status = dict(prime=prime, method=method, returncode=rc, seconds=time.time()-started,
                  verified=False, input_sha256=input_hash)
    Path(prefix+'.status.json').write_text(json.dumps(status, indent=2))
    if rc != 0:
        return None, status
    paths = []
    try:
        for i in range(1, len(polys)+1):
            count = int(Path(f'{prefix}_m{i}_nparts.txt').read_text().strip())
            raw = [Path(f'{prefix}_m{i}_part{j}.txt') for j in range(count)]
            # Singular write adds a newline to each physical string chunk.
            value = ''.join(p.read_text().removesuffix('\n') for p in raw)
            assert value
            files = write_chunks(f'{prefix}_multiplier{i}', value)
            paths.append(files)
        multipliers = verify_modular(paths, polys, C)
    except (OSError, ValueError, AssertionError) as error:
        status['failure'] = str(error)
        Path(prefix+'.status.json').write_text(json.dumps(status, indent=2))
        return None, status
    manifest = dict(prime=prime, names=names, input_sha256=input_hash,
                    verified_modular_identity=True, multipliers=paths,
                    identity='sum_i h_i*f_i=1 in F_p[x]',
                    terms=[len(h) for h in multipliers])
    manifest_path.write_text(json.dumps(manifest, indent=2))
    for path in OUT.glob(Path(prefix).name+'_m*_part*.txt'):
        path.unlink()
    for path in OUT.glob(Path(prefix).name+'_m*_nparts.txt'):
        path.unlink()
    status.update(verified=True, terms=sum(len(h) for h in multipliers))
    Path(prefix+'.status.json').write_text(json.dumps(status, indent=2))
    return multipliers, status


def attempt_rational(crt, modulus, C, qpolys):
    multipliers = []
    reconstructed = 0
    for residues in crt:
        coefficients = {}
        for monomial, residue in residues.items():
            value = rational_reconstruct(residue, modulus)
            if value is None:
                return None, dict(all_coefficients_reconstructed=False,
                                  reconstructed_before_failure=reconstructed)
            if value:
                coefficients[monomial] = value
            reconstructed += 1
        multipliers.append(C.from_dict(coefficients))
    total = C.constant(0)
    for h, f in zip(multipliers, qpolys):
        total += h*f
    if not total.is_one():
        return None, dict(all_coefficients_reconstructed=True,
                          reconstructed_coefficients=reconstructed,
                          exact_Q_identity_verified=False,
                          residual_terms=len(total-1))
    return multipliers, dict(all_coefficients_reconstructed=True,
                            reconstructed_coefficients=reconstructed,
                            exact_Q_identity_verified=True)


def recover(model, tag, primes, per_prime_seconds, total_seconds, min_primes=2, recover_only=False,
            method='lift'):
    data = read_json(model)
    assert not data.get('prime', 0), 'Rational source model required'
    names = data['variables'][::-1]
    strings = equations(data)
    C = fmpq_mpoly_ctx.get(names, ordering='degrevlex')
    qpolys = [fmpq_mpoly(e, C) for e in strings]
    input_hash = hashlib.sha256(json.dumps(strings).encode()).hexdigest()
    stem = OUT/tag
    started = time.time()
    deadline = started+total_seconds
    crt = [{} for _ in qpolys]
    modulus = 1
    used = []
    events = []
    result = dict(model=model, input_sha256=input_hash, names=names, method=method,
                  status='inconclusive_no_rational_certificate',
                  verified_characteristic_zero=False, used_primes=used, events=events,
                  caution='Nonunique modular lifts may vary. Only an exact Q identity is accepted.')
    for prime in primes:
        assert prime < 2**31 and fmpz(prime).is_prime(), prime
        if prime in used:
            continue
        remaining = deadline-time.time()
        if remaining <= 1:
            result['stopped_reason'] = 'total time budget'
            break
        if recover_only and not Path(f'{stem}_p{prime}.json').exists():
            events.append(dict(prime=prime, skipped='no saved modular certificate'))
            continue
        print('MODULAR LIFT START', prime, 'remaining', round(remaining, 2), flush=True)
        try:
            multipliers, event = generate_modular_lift(qpolys, names, prime, stem,
                min(per_prime_seconds, remaining), input_hash, reuse=True,
                allow_generate=not recover_only, method=method)
        except (ValueError, ZeroDivisionError) as error:
            events.append(dict(prime=prime, failure=str(error)))
            continue
        events.append(event)
        print('MODULAR LIFT END', json.dumps(event), flush=True)
        if multipliers is None:
            continue
        modular = [{m: int(c) for m, c in h.to_dict().items()} for h in multipliers]
        crt, modulus, changes = crt_merge(crt, modulus, modular, prime)
        used.append(prime)
        event.update(modulus_bits=modulus.bit_length(), support_changes=changes)
        if len(used) >= min_primes and time.time() < deadline:
            candidate, attempt = attempt_rational(crt, modulus, C, qpolys)
            event['rational_attempt'] = attempt
            print('RATIONAL ATTEMPT', json.dumps(attempt), flush=True)
            if candidate is not None:
                paths = [write_chunks(f'{stem}_Q_multiplier{i}', str(h))
                         for i, h in enumerate(candidate, 1)]
                result.update(status='exact_rational_certificate',
                              verified_characteristic_zero=True,
                              multipliers=paths, identity='sum_i h_i*f_i=1 over Q',
                              multiplier_terms=sum(len(h) for h in candidate))
                break
        result['seconds'] = time.time()-started
        Path(str(stem)+'.json').write_text(json.dumps(result, indent=2))
    result['seconds'] = time.time()-started
    result['crt_modulus_bits'] = modulus.bit_length()
    Path(str(stem)+'.json').write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2), flush=True)
    return result


def verify_saved(model, manifest):
    data = read_json(model)
    assert not data.get('prime', 0)
    saved = json.loads(Path(manifest).read_text())
    assert saved['verified_characteristic_zero']
    strings = equations(data)
    assert hashlib.sha256(json.dumps(strings).encode()).hexdigest() == saved['input_sha256']
    C = fmpq_mpoly_ctx.get(saved['names'], ordering='degrevlex')
    total = C.constant(0)
    assert len(saved['multipliers']) == len(strings)
    for files, e in zip(saved['multipliers'], strings):
        total += fmpq_mpoly(read_chunks(files), C)*fmpq_mpoly(e, C)
    assert total.is_one(), 'Saved rational identity failed'
    print('EXACT Q CERTIFICATE REVERIFIED', manifest, flush=True)


def self_test():
    p, q = 32003, 32009
    modulus = p*q
    count = 0
    for numerator in range(-71, 72, 7):
        for denominator in range(1, 38, 5):
            value = Fraction(numerator, denominator)
            residue = value.numerator*pow(value.denominator, -1, modulus) % modulus
            assert rational_reconstruct(residue, modulus) == fmpq(value.numerator, value.denominator)
            count += 1
    # The common-support CRT must also handle a coefficient that vanishes
    # at the first prime but not the second.
    old, mod, _ = crt_merge([{}], 1, [{}], p)
    merged, mod, _ = crt_merge(old, mod, [{(1,): p % q}], q)
    assert merged[0][(1,)] == p
    toy = OUT/'modular_bezout_toy_model.json'
    toy.write_text(json.dumps(dict(prime=0, variables=['x', 'y'], ranktwo='1',
                                  equations=['2*x+3*y-5', '3*x-2*y+1', 'x^2+y^2+1'])))
    result = recover(str(toy), 'modular_bezout_toy', [p, q], 5, 15)
    assert result['verified_characteristic_zero'], result
    verify_saved(str(toy), str(OUT/'modular_bezout_toy.json'))
    summary = dict(rational_reconstructions=count, disappearing_support_test=True,
                   two_prime_Singular_lift_and_exact_Q_recovery=True, result='PASS')
    (OUT/'modular_bezout_test.json').write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary), flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('model', nargs='?')
    ap.add_argument('--tag', default='modular_bezout')
    ap.add_argument('--primes', default='32003,32009,65521,65537,1000000007,1000000009')
    ap.add_argument('--per-prime-seconds', type=int, default=80)
    ap.add_argument('--total-seconds', type=int, default=300)
    ap.add_argument('--min-primes', type=int, default=2)
    ap.add_argument('--recover-only', action='store_true')
    ap.add_argument('--method', choices=['lift', 'liftstd'], default='lift')
    ap.add_argument('--verify-only', metavar='MANIFEST')
    ap.add_argument('--self-test', action='store_true')
    args = ap.parse_args()
    assert re.fullmatch(r'[A-Za-z0-9_.-]+', args.tag)
    assert 1 <= args.total_seconds <= 10800 and 1 <= args.per_prime_seconds <= 10800
    assert args.min_primes >= 1
    OUT.mkdir(exist_ok=True)
    if args.self_test:
        self_test()
    if args.model:
        if args.verify_only:
            verify_saved(args.model, args.verify_only)
        else:
            recover(args.model, args.tag, list(map(int, args.primes.split(','))),
                    args.per_prime_seconds, args.total_seconds,
                    args.min_primes, args.recover_only, args.method)
    elif not args.self_test:
        ap.error('provide a rational model or --self-test')


if __name__ == '__main__':
    main()
