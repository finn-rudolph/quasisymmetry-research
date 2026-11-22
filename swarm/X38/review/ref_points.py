# Last updated 2026-11-21 20:37 by the referee of X38 (Claude Opus 5.5)
"""Referee's second-writer and second-exporter checks for X38's closure (stage 10 implies stage 11).

No X38 code and no qslib writer/runner: own parser, own msolve writer, msolve called directly.
Cores:
  e50  = M50's independent exporter + elimination (swarm/M50/runs/elim_sym.core.out, 19 polys, valid off
         h0 g0 s0 (8h0 - g0) = 0; M50 result.md, NOTES.md);
  core10 = CORE10 (qexp + Singular elimination; swarm/M46/m46lib.load_core, hash-pinned).
Jobs (argument list):
  point P CORE h g s        unit test of the stage-10 core at one parameter point (DRL, no weights)
  line  P CORE g0 W         unit test on the whole line (3, g0, t), guard 3 g0 t (8h0 - g0 for e50) != 0,
                            Kummer weights W on (s1v, s2v, nr2, nr3, ni2) (K70)
A stage-10 [1] at a point (or on a line) implies that there is no stage-11 jet there: a stage-11 jet
truncates to a stage-10 jet (M60 REVIEW item 2: the stage <= 10 rows of the L = 11 export equal the L = 10 export).
Usage: python swarm/X38/review/ref_points.py OUTDIR job args...
"""
import hashlib
import os
import re
import subprocess
import sys
import time

sys.path.insert(0, 'swarm/M46')

JETS = ['s1v', 's2v', 'nr2', 'nr3', 'ni2']
M50 = 'swarm/M50/runs/elim_sym.core.out'
TERM = re.compile(r'([+-]?)([^+-]+)')


def parse_e50():
    rows = []
    for line in open(M50):
        if not line.startswith('CORE '):
            continue
        body = line.split(None, 2)[2].strip()
        poly = {}
        for sign, term in TERM.findall(body):
            c = -1 if sign == '-' else 1
            ex = {}
            for f in term.split('*'):
                if '^' in f:
                    v, e = f.split('^')
                    ex[v] = ex.get(v, 0) + int(e)
                elif re.fullmatch(r'\d+', f):
                    c *= int(f)
                else:
                    ex[f] = ex.get(f, 0) + 1
            assert set(ex) <= set(JETS) | {'h0', 'g0', 's0'}, ex
            j = tuple(ex.get(v, 0) for v in JETS)
            p = (ex.get('h0', 0), ex.get('g0', 0), ex.get('s0', 0))
            poly.setdefault(j, {})
            poly[j][p] = poly[j].get(p, 0) + c
        rows.append(poly)
    assert len(rows) == 19
    return rows


def parse_core10():
    import m46lib
    core = m46lib.load_core('stage10')
    assert len(core) == 19
    return core, m46lib.CORE_SHA256


def spec_point(core, P, h, g, s):
    out = []
    for row in core:
        r = {}
        for j, cp in row.items():
            v = sum(int(c) * pow(h, a, P) * pow(g, b, P) * pow(s, d, P) for (a, b, d), c in cp.items()) % P
            if v:
                r[j] = v
        if r:
            out.append(r)
    return out


def spec_line(core, P, g0, W):
    # (h, g, s) = (3, g0, t); exponents of the jets multiplied by W (Kummer), t last
    out = []
    for row in core:
        r = {}
        for j, cp in row.items():
            jw = tuple(e * w for e, w in zip(j, W))
            for (a, b, d), c in cp.items():
                key = jw + (d,)
                r[key] = (r.get(key, 0) + int(c) * pow(3, a, P) * pow(g0, b, P)) % P
        r = {k: v for k, v in r.items() if v}
        if r:
            out.append(r)
    return out


def write(path, polys, names, P):
    lines = []
    for poly in polys:
        terms = []
        for ex, c in sorted(poly.items(), reverse=True):
            c %= P
            assert 0 < c < P
            mono = ''.join('*%s^%d' % (n, e) for n, e in zip(names, ex) if e)
            terms.append('%d%s' % (c, mono))
        lines.append('+'.join(terms))
    txt = ','.join(names) + '\n' + str(P) + '\n' + ',\n'.join(lines) + '\n'
    open(path, 'w').write(txt)
    return hashlib.sha256(txt.encode()).hexdigest()


def run(path, threads=1, timeout=600):
    env = dict(os.environ, OMP_NUM_THREADS=str(threads))
    t = time.time()
    p = subprocess.run(['msolve', '-f', path, '-o', path + '.gb', '-t', str(threads), '-g', '2', '-l', '2'],
                       env=env, capture_output=True, text=True, timeout=timeout)
    dt = time.time() - t
    body = ''.join(l for l in open(path + '.gb') if not l.startswith('#')).strip()
    return p.returncode, dt, body


def main():
    outdir, job = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    P = int(sys.argv[3])
    which = sys.argv[4]
    if which == 'e50':
        core = parse_e50()
        src = hashlib.sha256(open(M50, 'rb').read()).hexdigest()
    else:
        core, src = parse_core10()
    if job == 'point':
        h, g, s = (int(x) % P for x in sys.argv[5:8])
        assert h * g * s % P and (which != 'e50' or (8 * h - g) % P)
        polys = spec_point(core, P, h, g, s)
        names = JETS
        tag = 'point_%s_%d_%d_%d_%d' % (which, P, h, g, s)
    else:
        g0 = int(sys.argv[5]) % P
        W = tuple(int(x) for x in sys.argv[6].split(','))
        polys = spec_line(core, P, g0, W)
        guard = {(0,) * 5 + (1,): 3 * g0 % P}           # 3 g0 t; times (8h0 - g0) for e50 (a nonzero constant)
        if which == 'e50':
            assert (24 - g0) % P
            guard = {k: v * (24 - g0) % P for k, v in guard.items()}
        polys = [{k + (0,): v for k, v in r.items()} for r in polys]
        polys.append({(0,) * 5 + (1, 1): guard[(0,) * 5 + (1,)], (0,) * 7: P - 1})   # zg * (guard) - 1
        names = JETS + ['t', 'zg']
        tag = 'line_%s_%d_g%d_w%s' % (which, P, int(sys.argv[5]), sys.argv[6].replace(',', ''))
    path = os.path.join(outdir, tag + '.ms')
    hsh = write(path, polys, names, P)
    rc, dt, body = run(path)
    print('%s: source sha256 %s, input sha256 %s, %d polys, rc %d, %.2f s, unit %s'
          % (tag, src[:16], hsh[:16], len(polys), rc, dt, body == '[1]:'), flush=True)
    if body != '[1]:':
        print('  basis head:', body[:300])


if __name__ == '__main__':
    main()


def control_stage9(outdir, P, which, h, g, s):
    """Positive control: the stage-9 rows alone (e50: first 7; CORE10: first 5) at the same point are
    not [1]; msolve -P 0 is not needed: the vdim is read from a DRL basis by counting standard monomials."""
    core = parse_e50()[:7] if which == 'e50' else parse_core10()[0][:5]
    polys = spec_point(core, P, h % P, g % P, s % P)
    path = os.path.join(outdir, 'control9_%s_%d.ms' % (which, P))
    write(path, polys, JETS, P)
    rc, dt, body = run(path)
    print('control stage-9 rows only (%s, P %d): %d polys, %.2f s, unit %s, basis length %d'
          % (which, P, len(polys), dt, body == '[1]:', body.count(',') + 1), flush=True)


def vdim_from_basis(path, names=JETS):
    """Count standard monomials of a reduced DRL basis written by msolve -g 2 (leading term first)."""
    body = ''.join(l for l in open(path) if not l.startswith('#')).strip().lstrip('[').rstrip(']:')
    lead = []
    for poly in body.split(','):
        t = poly.strip().split('+')[0]
        e = [0] * len(names)
        for f in t.split('*')[1:]:
            v, k = f.split('^')
            e[names.index(v)] += int(k)
        lead.append(tuple(e))
    bound = [max((l[i] for l in lead if sum(l) == l[i]), default=None) for i in range(len(names))]
    assert all(b is not None for b in bound), 'not zero-dimensional'
    count = 0

    def rec(i, cur):
        nonlocal count
        if i == len(names):
            if not any(all(c >= x for c, x in zip(cur, l)) for l in lead):
                count += 1
            return
        for k in range(bound[i]):
            rec(i + 1, cur + [k])
    rec(0, [])
    return count
