"""M24: R*(9) on fixed second jets (exact mod p).  For each slice (a,h,k,r,t) with strain s = (r+t)/2 != 0:
build M22's W-line model (X29's exact exporter + [x^j] d_y G(x,0,0) = 0, j <= L-4) and test with msolve
    base        : unit ideal  <=> no stage-L jet with W = 0 along the line over this second jet;
    T*(k*chi_xxy - 2h(h^2+k^2)) - 1  and  T*(chi_xxz - 2(h^2+k^2)) - 1 : unit <=> every such jet has the helicoid
                  values of B0'' (statement R*(L)).
Slices: M22's special list, seeded random ones OFF the hypersurface a h^2 = k (r - h), and seeded random ones ON it
(r := h + a h^2 / k), including a = 0 (h = r) and h = 0 (r = 0).
Usage: swarm/sw run M24 swarm/M24/rstar_sweep.py <stage> <prime> <seed> <n_off> <n_on>
"""
import sys, json, random, time, subprocess
from fractions import Fraction
from pathlib import Path
sys.path.insert(0, 'swarm/M22'); sys.path.insert(0, 'swarm/X29'); sys.path.insert(0, 'swarm/X13')
from wline_model import build, answer, chi_coeffs
from line_model import poly_str, write_ms

L = int(sys.argv[1]); prime = int(sys.argv[2]); seed = int(sys.argv[3]); n_off = int(sys.argv[4]); n_on = int(sys.argv[5])
rng = random.Random(seed)


def rnd(nz=False):
    while True:
        v = Fraction(rng.randint(-6, 6), rng.randint(1, 4))
        if v != 0 or not nz:
            return v


def msolve(src, seconds=200):
    out = src + '.ans'
    r = subprocess.run(['taskset', '-c', '16-19', 'timeout', str(seconds), 'msolve', '-f', src, '-o', out, '-t', '4', '-g', '1'],
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    txt = Path(out).read_text() if Path(out).exists() else ''
    Path(src).unlink(missing_ok=True); Path(out).unlink(missing_ok=True)
    return r.returncode, answer(txt)


slices = []
special = [(1, 1, 1, 1, 1), (0, 1, 1, 1, 1), (0, 1, 1, 2, 1), (1, 0, 1, 1, 1), (0, 0, 1, 1, 1), (2, 1, 1, 1, 2),
           (1, 1, 1, 1, 0), (1, 1, 1, 0, 1), (0, 2, 1, 2, 0), (0, 1, 1, 1, -3), (1, 1, -1, 1, 1),
           (Fraction(1, 5), 1, 1, 2, 3), (3, -2, 1, 1, 1), (0, 1, 1, 1, 2),
           # on the hypersurface (M22's list)
           (1, 1, 1, 2, 1), (1, 1, 1, 2, -5), (2, 1, 1, 3, 0), (Fraction(1, 2), 3, 2, Fraction(21, 4), 1),
           (1, 0, 1, 0, 1), (2, 0, 1, 0, -3), (0, 2, 1, 2, 5), (0, -1, 2, -1, 1), (0, 0, 1, 0, 1)]
for sl in special:
    slices.append(('special', sl))
for _ in range(n_off):
    while True:
        a, h, r, t = rnd(), rnd(), rnd(), rnd()
        if r + t != 0 and a * h * h - (r - h) != 0:
            break
    slices.append(('off', (a, h, 1, r, t)))
for i in range(n_on):
    while True:
        a, h, k, t = rnd(), rnd(), rnd(nz=True), rnd()
        if i % 5 == 3:
            a = Fraction(0)
        if i % 5 == 4:
            h = Fraction(0)
        r = h + a * h * h / k
        if r + t != 0:
            break
    slices.append(('on', (a, h, k, r, t)))

Path('swarm/M24/runs').mkdir(exist_ok=True)
res = []; ts = time.time(); fails = []
for i, (kind, sl) in enumerate(slices):
    a, h, k, r, t = [Fraction(v) for v in sl]
    pars = [str(v) for v in (a, h, k, r, t)]
    Phi = a * h * h - k * (r - h)
    rec = dict(kind=kind, pars=pars, Phi=str(Phi), two_s=str(r + t))
    try:
        M = build(L, pars, prime, 'all', False, verbose=False)
        C = M.ctx; names = list(M.names)
        eqs = [e for e in M.eqs if e]
        chi3 = chi_coeffs(M, 3)
        sc = M.scalar
        t_xxy = sc(k) * 2 * chi3.get((2, 1, 0), C.constant(0)) - sc(2 * h * (h * h + k * k))
        t_xxz = 2 * chi3.get((2, 0, 1), C.constant(0)) - sc(2 * (h * h + k * k))
        if any(e.is_constant() for e in eqs):
            rec.update(base='unit (constant equation)', xxy='unit', xxz='unit')
        else:
            active = sorted(set(j for e in eqs for j, d in enumerate(e.degrees()) if d > 0))
            base = [poly_str(e, names) for e in eqs]
            vs = [names[j] for j in active][::-1] or ['dummy']
            src = f'swarm/M24/runs/rs_{prime}_{seed}_{i}.ms'
            write_ms(src, vs, prime, base)
            rc, ans = msolve(src)
            rec['base'] = 'unit' if ans in ('[1]:', '[1]') else ('nonunit ' + ans[:120] if rc == 0 else f'rc {rc}')
            for nm, g in (('xxy', t_xxy), ('xxz', t_xxz)):
                if rec['base'] == 'unit':
                    rec[nm] = 'unit'; continue
                if not g:
                    rec[nm] = 'unit (target identically zero)'; continue
                if g.is_constant():
                    rec[nm] = 'FAIL (target is a non-zero constant)'; continue
                used = set(active) | {j for j, d in enumerate(g.degrees()) if d > 0}
                vs2 = ['T'] + [names[j] for j in sorted(used)][::-1]
                write_ms(src, vs2, prime, base + [poly_str(g, names, prefix='T') + '+' + str(prime - 1)])
                rc, ans = msolve(src)
                rec[nm] = 'unit' if ans in ('[1]:', '[1]') else ('FAIL nonunit ' + ans[:120] if rc == 0 else f'rc {rc}')
    except Exception as ex:
        rec['error'] = repr(ex)
    ok = rec.get('xxy', '').startswith('unit') and rec.get('xxz', '').startswith('unit')
    onhyp = (Phi == 0)
    consistent = ok and (onhyp or rec.get('base', '').startswith('unit'))
    rec['Rstar'] = ok; rec['consistent_with_M22'] = consistent
    if not consistent:
        fails.append(pars)
    res.append(rec)
    print(i, kind, pars, 'Phi' + ('=0' if onhyp else '!=0'), '| base:', rec.get('base', rec.get('error'))[:60],
          '| xxy:', rec.get('xxy'), '| xxz:', rec.get('xxz'), flush=True)
print('DONE', len(slices), 'slices,', round(time.time() - ts), 's; R*(%d) holds on' % L, sum(r['Rstar'] for r in res),
      '; failures or undecided:', fails)
Path(f'swarm/M24/runs/rstar_sweep_L{L}_p{prime}_seed{seed}.json').write_text(json.dumps(res, indent=1))
