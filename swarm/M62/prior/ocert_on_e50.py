"""M62 prior-art check, test 1: run OCERT's verifier (swarm/M49/verify_exact.py, unchanged) on M50's independently
exported and eliminated core (e50 core, swarm/M50/runs/elim_sym.core.out, sha256 415b9ca9...) instead of CORE10.

The verifier's only input from the core is m46lib.load_core('stage10') (19 dicts {e5: {a3: int}}); it is replaced
here by a loader of the e50 core (Singular output, own parser).  Control: the same run on CORE10 must pass.
Also reported per polynomial: B-degree d_j, whether the chart polynomial Phi_j vanishes at O*(p) identically, and
the number of (b) identities that fail per polynomial (which e50 polynomials are killed by OCERT's functionals).

usage: ocert_on_e50.py <decompressed cert_full.json> [e50 core file]
"""
import sys, os, re, json, time, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'swarm', 'M49'))
import verify_exact as V           # noqa: E402  (M49's verifier; imports M49's m46lib)
import m46lib                      # noqa: E402

X = ['s1v', 's2v', 'nr2', 'nr3', 'ni2']
PARS = ['h0', 'g0', 's0']
TERM = re.compile(r'([+-]?)([^+-]+)')


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for ch in iter(lambda: f.read(1 << 20), b''):
            h.update(ch)
    return h.hexdigest()


def parse_poly(s):
    """Singular polynomial text (short = 0, integer coefficients) -> {e5: {a3: int}}"""
    q = {}
    for sign, body in TERM.findall(s.strip()):
        fac = body.split('*')
        c = 1
        e = [0] * 5
        a = [0] * 3
        for f in fac:
            if f[0].isdigit():
                c *= int(f)
                continue
            if '^' in f:
                v, k = f.split('^'); k = int(k)
            else:
                v, k = f, 1
            if v in X:
                e[X.index(v)] += k
            elif v in PARS:
                a[PARS.index(v)] += k
            else:
                raise ValueError('unexpected variable %s' % v)
        if sign == '-':
            c = -c
        d = q.setdefault(tuple(e), {})
        d[tuple(a)] = d.get(tuple(a), 0) + c
    return {e: {a: c for a, c in d.items() if c} for e, d in q.items() if any(d.values())}


def load_e50(path):
    polys, stages = [], []
    for line in open(path):
        if not line.startswith('CORE '):
            continue
        _, st, body = line.split(' ', 2)
        stages.append(int(st))
        polys.append(parse_poly(body))
    return polys, stages


def run(label, F, cert_path):
    t0 = time.time()
    V.m46lib.load_core = lambda stage='stage10': F
    cert, line, par, free, f5, K = V.load_cert(cert_path)
    Phi = V.build_phi(par, line)
    # per-polynomial report: B-degree, constant term of Phi_j at O* (monomial index 0 = degree 0)
    i0 = V.I5[(0, 0, 0, 0, 0)]
    vanish = [i0 not in row for row in Phi]
    fn, fb, fa, nb, na = V.verify(K, f5, Phi, par, verbose=False)
    # (b) failures per polynomial
    GP, WP = V.Pw(par[1]), V.Pw(16 * par[0] + par[1])
    bycol = {s: {} for s in range(len(f5))}
    for (m, s), v in K.items():
        bycol[s][m] = v
    perj = []
    for j, row in enumerate(Phi):
        bad = 0
        for s in range(len(f5)):
            A = max(v[1] for v in bycol[s].values()); Bx = max(v[2] for v in bycol[s].values())
            tot = V.ZERO
            for m, (N, a, b) in bycol[s].items():
                ph = row.get(m)
                if ph is not None:
                    tot = tot + ph * N * GP[A - a] * WP[Bx - b]
            bad += not tot.is_zero()
        perj.append(bad)
    bd = [max(m46lib.bdeg(e) for e in q) for q in F]
    print('%s: %d polynomials; B-degrees %s' % (label, len(F), bd))
    print('  Phi_j(O*) = 0 identically: %s' % ''.join('1' if v else '0' for v in vanish))
    print('  (n) violations %d; (b) violations %d of %d; (a) violations %d of %d   [%.0fs]' % (fn, fb, nb, fa, na, time.time() - t0))
    print('  (b) failures per polynomial (of 38 functionals): %s' % perj)
    ok = fn == 0 and fb == 0 and fa == 0
    print('  RESULT %s: %s' % (label, 'CERTIFICATE VERIFIED on this core' if ok else 'FAILED on this core'), flush=True)
    return ok, perj


def main():
    cert_path = sys.argv[1]
    e50_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, 'swarm', 'M50', 'runs', 'elim_sym.core.out')
    print('certificate %s sha256 %s' % (cert_path, sha(cert_path)))
    print('e50 core %s sha256 %s' % (e50_path, sha(e50_path)))
    print('CORE10 %s sha256 %s; cache %s sha256 %s' % (m46lib.CORE, sha(m46lib.CORE), m46lib.CACHE, sha(m46lib.CACHE)), flush=True)
    E, st = load_e50(e50_path)
    print('e50 core: %d polynomials, stages %s, terms %s' % (len(E), st, [sum(len(d) for d in q.values()) for q in E]), flush=True)
    C = m46lib.load_core('stage10')
    print('CORE10: 19 polynomials, terms %s' % [sum(len(d) for d in q.values()) for q in C], flush=True)
    run('CORE10 (control)', C, cert_path)
    run('e50 core', E, cert_path)


if __name__ == '__main__':
    main()
