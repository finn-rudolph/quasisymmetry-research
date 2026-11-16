"""M22 route 4: exhaustive scan of a PLANE of second jets over a small prime field.
Parametric W-line model with two free low parameters (default h, r; a, k, t from --pars); for EVERY (v1, v2) in F_p^2
specialise and decide with msolve whether the stage-L ideal with W = 0 along the line is the unit ideal.
Prediction: non-unit  <=>  s = 0  or  a h^2 = k (r - h).  Every deviation is reported.
Usage: swarm/sw run M22 swarm/M22/scan_wplane.py <stage> a,h,k,r,t <free1,free2> <prime> <logfile>"""
import sys, json, time, subprocess
from fractions import Fraction
from pathlib import Path
sys.path.insert(0, 'swarm/X29'); sys.path.insert(0, 'swarm/X13'); sys.path.insert(0, 'swarm/M22')
from parametric_model import ParametricModel
from wline_model import dyG_series
from line_model import poly_str, write_ms
from line_param import answer

L = int(sys.argv[1]); pars = sys.argv[2].split(','); free = sys.argv[3].split(','); prime = int(sys.argv[4])
log = open(sys.argv[5], 'w')


def say(*a):
    print(*a, file=log, flush=True)


M = ParametricModel(L, pars, free, prime, (), rank=False, relations={})
M.span = False
C = M.ctx; names = list(M.names)
for lev in (1, 2):
    assert not any(M.residual(lev))
for lev in range(3, L + 1):
    last = (lev == L and lev >= 4)
    M.step(lev, last)
    if not last:
        M.eqs.append(dyG_series(M, lev - 3)[lev - 3]); M.eliminate(lev)
eqs = [e for e in M.eqs if e]
j1, j2 = names.index(free[0]), names.index(free[1])
fix = {n: Fraction(v) for n, v in zip(['a', 'h', 'k', 'r', 't'], pars)}


def modp(fr):
    return fr.numerator * pow(fr.denominator, -1, prime) % prime


say('built', len(eqs), 'equations; free', free, 'fixed', {k: str(v) for k, v in fix.items() if k not in free})
tag = f'swarm/M22/runs/scanw_{prime}_{"".join(free)}'
dev = []; nonunit = 0; fails = 0; t0 = time.time()
for v1 in range(prime):
    for v2 in range(prime):
        val = {k: modp(v) for k, v in fix.items()}
        val[free[0]] = v1; val[free[1]] = v2
        s2 = (val['r'] + val['t']) % prime
        Phi = (val['a'] * val['h'] ** 2 - val['k'] * (val['r'] - val['h'])) % prime
        predicted_nonunit = (s2 == 0) or (Phi == 0)
        sub = list(C.gens()); sub[j1] = C.constant(v1); sub[j2] = C.constant(v2)
        es = [e.compose(*sub) for e in eqs]; es = [e for e in es if e]
        if any(e.is_constant() for e in es):
            unit = True
        elif not es:
            unit = False
        else:
            used = sorted({j for e in es for j, d in enumerate(e.degrees()) if d > 0})
            write_ms(tag + '.ms', [names[j] for j in used][::-1], prime, [poly_str(e, names) for e in es])
            r = subprocess.run(['taskset', '-c', '12-15', 'timeout', '60', 'msolve', '-f', tag + '.ms', '-o', tag + '.out',
                                '-t', '1', '-g', '1'], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            a_ = answer(Path(tag + '.out').read_text()) if Path(tag + '.out').exists() else ''
            Path(tag + '.out').unlink(missing_ok=True)
            if r.returncode != 0:
                fails += 1; say('msolve failure at', v1, v2); continue
            unit = a_ in ('[1]:', '[1]')
        nonunit += (not unit)
        if unit == predicted_nonunit:
            dev.append((v1, v2, 'unit' if unit else 'nonunit', 's2=%d' % s2, 'Phi=%d' % Phi))
            say('DEVIATION', dev[-1])
    if v1 % 10 == 9:
        say('progress', free[0], '<=', v1, 'nonunit', nonunit, 'deviations', len(dev), 'fails', fails, round(time.time() - t0), 's')
Path(tag + '.ms').unlink(missing_ok=True)
say('SCAN DONE stage', L, 'pars', pars, 'free', free, 'prime', prime, 'points', prime * prime, 'non-unit', nonunit,
    'deviations from the prediction', len(dev), dev[:40], 'msolve failures', fails, 'seconds', round(time.time() - t0))
