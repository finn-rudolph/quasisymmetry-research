"""Generate/verify exact rational ideal-membership certificates for X29.

Run only through ``swarm/sw run X29``.  This helper is deliberately not
run by a delegated agent while the lane's one heavy job is occupied.
Input models may be read from another lane; every output is in X29/runs.
An exact identity is decisive even if the generating solver is buggy.
"""
import argparse
import gzip
import hashlib
import json
import os
import re
import resource
import subprocess
import sys
import time
from pathlib import Path

from flint import fmpq_mpoly, fmpq_mpoly_ctx

sys.path.insert(0, 'swarm/X13')
from artifacts import equations, read_json


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('model')
    ap.add_argument('--tag', default='bezout')
    ap.add_argument('--seconds', type=int, default=180)
    ap.add_argument('--verify-only', action='store_true')
    ap.add_argument('--target', default='1', help='Polynomial to certify in the ideal')
    args = ap.parse_args()
    assert re.fullmatch(r'[A-Za-z0-9_.-]+', args.tag), 'tag must be a basename'
    assert re.fullmatch(r'[A-Za-z0-9_+*/^(). \n-]+', args.target), 'polynomial target only'
    assert 1 <= args.seconds <= 10800
    d = read_json(args.model)
    assert not d.get('prime', 0), 'A modular model cannot yield a Q certificate'
    eqs = equations(d)
    names = d['variables'][::-1]
    outdir = Path('swarm/X29/runs')
    outdir.mkdir(exist_ok=True)
    stem = outdir / args.tag
    C = fmpq_mpoly_ctx.get(names, ordering='degrevlex')
    target = fmpq_mpoly(args.target, C)
    canonical_target = str(target)
    body = 'ring r=0,(' + ','.join(names) + '),dp;\n'
    body += 'ideal I=' + ',\n'.join(eqs) + ';\n'
    body += 'matrix T=lift(I,ideal(' + canonical_target + '));\n'
    body += 'print("LIFT_RETURNED");\n'
    body += ('int i;for(i=1;i<=nrows(T);i++){write("' + str(stem) +
             '_"+string(i)+".txt",string(T[i,1]));}\nquit;\n')
    start = time.time()

    def limits():
        resource.setrlimit(resource.RLIMIT_FSIZE, (1900000, 1900000))
        resource.setrlimit(resource.RLIMIT_CORE, (0, 0))

    if not args.verify_only:
        for i in range(1, len(eqs) + 1):
            for suffix in ('.txt', '.txt.gz'):
                Path(f'{stem}_{i}{suffix}').unlink(missing_ok=True)
        fds = ()
        if len(body.encode()) < 1700000:
            source = str(stem) + '.sing'
            Path(source).write_text(body)
        else:
            fd = os.memfd_create('X29_bezout_input')
            os.write(fd, body.encode())
            os.lseek(fd, 0, 0)
            source = f'/proc/self/fd/{fd}'
            fds = (fd,)
        command = ['Singular', '-q', source]
        with open(str(stem) + '.txt', 'w') as log:
            try:
                rc = subprocess.run(command, stdout=log, stderr=subprocess.STDOUT,
                                    timeout=args.seconds, pass_fds=fds,
                                    preexec_fn=limits).returncode
            except subprocess.TimeoutExpired:
                rc = 124
        for fd in fds:
            os.close(fd)
        status = dict(returncode=rc, elapsed_seconds=time.time() - start,
                      command=command, generated_only=True)
        Path(str(stem) + '.status.json').write_text(json.dumps(status, indent=2))
        print('Singular lift', status, flush=True)
        assert rc == 0, 'No certificate: solver failed or reached a resource limit'

    total = C.constant(0)
    terms = 0
    for i, e in enumerate(eqs, 1):
        raw = Path(f'{stem}_{i}.txt')
        zipped = Path(str(raw) + '.gz')
        value = (raw.read_text() if raw.exists()
                 else gzip.decompress(zipped.read_bytes()).decode()).strip()
        multiplier = fmpq_mpoly(value, C)
        total += multiplier * fmpq_mpoly(e, C)
        terms += len(multiplier)
        data = gzip.compress(value.encode(), mtime=0)
        assert len(data) < 1900000, 'Certificate artifact exceeds lane size cap'
        zipped.write_bytes(data)
        raw.unlink(missing_ok=True)
    assert total == target, 'Claimed ideal-membership identity failed exact verification'
    result = dict(model=args.model,
                  input_sha256=hashlib.sha256(json.dumps(eqs).encode()).hexdigest(),
                  target=canonical_target, verified=True, characteristic=0,
                  arithmetic='independent python-flint fmpq_mpoly',
                  identity='sum_i h_i*f_i=target', input_equations=len(eqs),
                  multiplier_terms=terms, seconds=time.time() - start)
    Path(str(stem) + '.json').write_text(json.dumps(result, indent=2))
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
