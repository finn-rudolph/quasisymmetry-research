"""M123 referee: test inputs for refcheck.py's code paths that the ray certificates do not exercise.

(a) shift: a copy of a ray certificate with every multiplier times e^K and TARGET e^K (a valid certificate of
    DEN * e^K); refcheck must accept it with --target 'e^K' and reject it with another target.
(b) lines: for each LINES family of swarm/M123/cluster/README.md, the generator block that the lane's own code
    (lane/affcert.py system(), lane/param_system.py) writes, with its DIVIDED line, then TARGET, DEN 1 and no rows.
    refcheck must pass its generator check (and then fail the identity, since there are no rows).

usage: make_tests.py shift CERT OUT K
       make_tests.py lines RESIDUALS OUTDIR
"""
import os
import sys
from types import SimpleNamespace

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M123', 'lane'))

LINES = {   # TAG: (family "params h g s eps", guards), from swarm/M123/cluster/README.md, LINES
    '1g1': ('t 1 t 1 1', 't'),
    '1m2s': ('t 1 (-2) t 1', 't'),
    '36s': ('t 3 6 t 1', 't'),
    '3m12s': ('t 3 (-12) t 1', 't'),
    '3g2': ('t 3 t 2 1', 't'),
    '3m7s': ('t 3 (-7) t 1', 't'),
    'hm72': ('t t (-7) 2 1', 't'),
    'M60gen': ('t 3+5*t (-7)+2*t 2+11*t 1', '3+5*t,(-7)+2*t,2+11*t'),
    'lineA': ('t 1+2*t 3-t 2+3*t 1', '1+2*t,3-t,2+3*t'),
}


def shift(cert, out, K):
    with open(cert) as f, open(out, 'w') as g:
        for ln in f:
            if ln.startswith('TARGET '):
                g.write(f'TARGET 1:0,0,0,0,0,{K}\n')
                continue
            parts = ln.split(' ')
            if len(parts) == 3 and parts[0].isdigit() and ',' in parts[1]:
                mu = parts[1].split(',')
                mu[5] = str(int(mu[5]) + K)
                g.write(f'{parts[0]} {",".join(mu)} {parts[2]}')
            else:
                g.write(ln)


def lines(res, outdir):
    import affcert
    os.makedirs(outdir, exist_ok=True)
    for tag, (fam, guards) in LINES.items():
        params, h, g, s, eps = fam.split()
        args = SimpleNamespace(residuals=res, params=params, h=h, g=g, s=s, eps=eps, divide_guards=guards, guards=None)
        names, gens, divided = affcert.system(args)
        with open(os.path.join(outdir, f'{tag}_gens.cert'), 'w') as fh:
            fh.write(f'# referee test: generator block of lane/affcert.py system(); variables {",".join(names)}; D 0\n')
            fh.write(f'# family: params {params}; h = {h}; g = {g}; s = {s}; eps = {eps}; guards none; divided {guards}\n')
            fh.write('# residuals sha256 (see refcheck)\n')
            fh.write(f'generators {len(gens)}\n')
            for f in gens:
                fh.write(' '.join(f'{c}:' + ','.join(map(str, m)) for m, c in f) + '\n')
            fh.write('DIVIDED ' + ';'.join(','.join(map(str, k)) for k in divided) + '\n')
            fh.write('TARGET 1:0,0,0,0,0,0\nDEN 0x1\nrows 0\n')
        print(tag, 'divided powers', divided, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'shift':
        shift(sys.argv[2], sys.argv[3], int(sys.argv[4]))
    else:
        lines(sys.argv[2], sys.argv[3])
