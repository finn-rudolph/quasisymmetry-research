"""Prepare/run a bounded Singular Q lift and independently verify its witness.

Run Python only through swarm/sw run X33. Default action writes the job;
--run explicitly starts Singular. All created files stay in X33/runs.
Singular writes bounded string chunks, so no multiplier artifact exceeds 2MB.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import gzip
import hashlib
import json
from math import gcd, lcm
from pathlib import Path
import re
import resource
import subprocess
import time

from flint import fmpq, fmpq_mpoly, fmpq_mpoly_ctx

HERE = Path(__file__).resolve().parent
OUT = HERE / 'runs'
CHUNK = 750000


def read_json(path):
    path = Path(path)
    return json.loads(gzip.decompress(path.read_bytes()) if path.suffix == '.gz'
                      else path.read_text())


def equations(path, model):
    values = list(model.get('equations', []))
    for name in model.get('equation_files', []):
        candidate = Path(name)
        if not candidate.exists():
            candidate = path.parent / name
        values.extend(read_json(candidate))
    return values


def primitive_scale(poly):
    """Return a nonzero rational s such that s*poly is primitive integral."""
    coefficients = [Fraction(str(c)) for c in poly.to_dict().values()]
    assert coefficients
    denominator = 1
    for c in coefficients:
        denominator = lcm(denominator, c.denominator)
    content = 0
    for c in coefficients:
        content = gcd(content, c.numerator * (denominator // c.denominator))
    return fmpq(denominator, abs(content))


def limits():
    resource.setrlimit(resource.RLIMIT_FSIZE, (1900000, 1900000))
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))


def verify(stem, modelpath, selected, original, names, scales, input_hash, started):
    C = fmpq_mpoly_ctx.get(names, ordering='degrevlex')
    total = C.constant(0)
    records = []
    count_terms = 0
    for i, index in enumerate(selected, 1):
        count_path = Path(f'{stem}_m{i}_nparts.txt')
        count = int(count_path.read_text().strip())
        assert count > 0
        chunks = []
        paths = []
        for k in range(count):
            raw = Path(f'{stem}_m{i}_part{k}.txt')
            zipped = Path(str(raw) + '.gz')
            if raw.exists():
                # Singular's write adds a line ending; remove only that ending,
                # without disturbing a token split across consecutive chunks.
                value = raw.read_text().rstrip('\r\n')
            else:
                value = gzip.decompress(zipped.read_bytes()).decode()
            chunks.append(value)
            blob = gzip.compress(value.encode(), mtime=0)
            assert len(blob) < 1900000
            zipped.write_bytes(blob)
            raw.unlink(missing_ok=True)
            paths.append(str(zipped.relative_to(HERE)))
        text = ''.join(chunks)
        multiplier = fmpq_mpoly(text, C)
        input_poly = fmpq_mpoly(original[index], C)
        scale = fmpq(scales[i-1])
        # Singular solves sum h_i*(scale_i*f_i)=1. Verify against the
        # ORIGINAL saved input polynomials, with scales explicitly retained.
        total += multiplier * scale * input_poly
        count_terms += len(multiplier)
        records.append({'input_index_zero_based': index, 'scale': scales[i-1],
                        'multiplier_chunks': paths, 'terms': len(multiplier),
                        'sha256': hashlib.sha256(text.encode()).hexdigest()})
    assert total.is_one(), 'Exact Q Bezout identity failed; no exclusion proved.'
    result = {'format': 'X33 exact rational Bezout certificate v1',
              'model': str(modelpath), 'input_sha256': input_hash,
              'identity': 'sum_i h_i * scale_i * original_f_i = 1',
              'characteristic': 0, 'verified': True,
              'arithmetic': 'independent python-flint fmpq_mpoly',
              'variables': names, 'input_equations': len(original),
              'selected_equations': selected, 'multipliers': records,
              'multiplier_terms': count_terms,
              'seconds': round(time.time()-started, 3)}
    Path(str(stem) + '.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k != 'multipliers'}), flush=True)
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('model')
    ap.add_argument('--tag', default='slice0_Q_bezout')
    ap.add_argument('--indices', default='', help='Comma-separated zero-based equation subset; empty means all.')
    ap.add_argument('--method', choices=['lift', 'liftstd', 'stdlift'], default='lift')
    ap.add_argument('--primitive', action='store_true', help='Scale input generators to primitive integer polynomials.')
    ap.add_argument('--natural-order', action='store_true')
    ap.add_argument('--run', action='store_true', help='Run Singular after preparing; otherwise only prepare.')
    ap.add_argument('--verify-only', action='store_true')
    ap.add_argument('--seconds', type=int, default=120)
    args = ap.parse_args()
    assert re.fullmatch(r'[A-Za-z0-9_.-]+', args.tag) and '..' not in args.tag
    assert 1 <= args.seconds <= 10800
    assert not (args.run and args.verify_only)
    started = time.time()
    path = Path(args.model)
    d = read_json(path)
    assert not d.get('prime', 0), 'Only rational input yields a Q certificate.'
    eqs = equations(path, d)
    input_hash = hashlib.sha256(json.dumps(eqs, separators=(',', ':')).encode()).hexdigest()
    selected = [int(x) for x in args.indices.split(',')] if args.indices else list(range(len(eqs)))
    assert selected and len(set(selected)) == len(selected)
    assert all(0 <= i < len(eqs) for i in selected)
    names = d['variables'][:] if args.natural_order else d['variables'][::-1]
    C = fmpq_mpoly_ctx.get(names, ordering='degrevlex')
    polys = [fmpq_mpoly(eqs[i], C) for i in selected]
    scales = [str(primitive_scale(f) if args.primitive else fmpq(1)) for f in polys]
    scaled = [f * fmpq(s) for f, s in zip(polys, scales)]
    stem = OUT / args.tag
    # Keep job paths relative to the repository, making clean checkouts portable.
    relstem = Path('swarm/X33/runs') / args.tag
    metadata_path = Path(str(stem) + '.input.json')
    metadata = {'model': str(path), 'input_sha256': input_hash, 'selected': selected,
                'variables': names, 'scales': scales, 'method': args.method,
                'target': '1', 'input_terms': sum(len(f) for f in polys),
                'degrees': [int(f.total_degree()) for f in polys]}
    if args.verify_only:
        saved = read_json(metadata_path)
        assert saved['input_sha256'] == input_hash, 'Input changed since job generation.'
        verify(stem, path, saved['selected'], eqs, saved['variables'], saved['scales'], input_hash, started)
        return
    OUT.mkdir(exist_ok=True)
    metadata_path.write_text(json.dumps(metadata, indent=2) + '\n')
    body = 'ring r=0,(' + ','.join(names) + '),dp;\nshort=0;\noption(redSB);\n'
    body += 'ideal I=' + ',\n'.join(map(str, scaled)) + ';\n'
    if args.method == 'lift':
        body += 'matrix T=lift(I,ideal(1));\n'
    else:
        if args.method == 'liftstd':
            body += 'matrix T; ideal G=liftstd(I,T);\n'
        else:
            body += 'ideal G=std(I); matrix T;\n'
        body += 'print("BASIS_SIZE="+string(size(G)));\n'
        body += 'if(size(G)!=1 || G[1]!=1){print("NOT_UNIT_BASIS");quit;}\n'
        if args.method == 'stdlift':
            body += 'T=lift(I,ideal(1));\n'
    body += 'print("LIFT_RETURNED");\nint i,j,n,k;string s;\n'
    body += ('for(i=1;i<=nrows(T);i++){s=string(T[i,1]);k=0;'
             f'for(j=1;j<=size(s);j=j+{CHUNK}){{n=size(s)-j+1;'
             f'if(n>{CHUNK}){{n={CHUNK};}}'
             'write("'+str(relstem)+'_m"+string(i)+"_part"+string(k)+".txt",s[j,n]);k++;}'
             'write("'+str(relstem)+'_m"+string(i)+"_nparts.txt",string(k));}\n'
             'print("ALL_MULTIPLIERS_WRITTEN");\nquit;\n')
    assert len(body.encode()) < 1900000, 'Source exceeds artifact limit: use a smaller generator subset.'
    source = Path(str(stem) + '.sing')
    source.write_text(body)
    print('EXPORTED', str(source), json.dumps(metadata), flush=True)
    if not args.run:
        return
    for old in OUT.glob(args.tag + '_m*_part*.txt'):
        old.unlink()
    for old in OUT.glob(args.tag + '_m*_nparts.txt'):
        old.unlink()
    logfile = Path(str(stem) + '.txt')
    with logfile.open('w') as log:
        try:
            status = subprocess.run(['Singular', '-q', str(source)], stdout=log,
                                    stderr=subprocess.STDOUT, timeout=args.seconds,
                                    preexec_fn=limits).returncode
        except subprocess.TimeoutExpired:
            status = 124
    elapsed = round(time.time()-started, 3)
    outcome = {'returncode': status, 'seconds': elapsed, 'verified': False,
               'source': str(source), 'input_sha256': input_hash}
    Path(str(stem) + '.status.json').write_text(json.dumps(outcome, indent=2) + '\n')
    print('SINGULAR', json.dumps(outcome), flush=True)
    assert status == 0, 'No certificate: process failed or reached resource limits.'
    assert 'ALL_MULTIPLIERS_WRITTEN' in logfile.read_text(), 'No complete lift was written.'
    verify(stem, path, selected, eqs, names, scales, input_hash, started)


if __name__ == '__main__':
    main()
