"""M22 route 4: for a prime p, build the W-line model with (h, r) free (a, k, t fixed), then for every value h0 in a
range specialise h and decide the r-LINE over the algebraic closure of F_p: pseudo-elimination with r-only pivots,
then msolve on  core + <T1*(2s) - 1> + <T2*Phi - 1> + <G_i*pivot_i - 1>.  Non-unit lines are reported with the
leading ideal; the pivot values of r are then checked as fixed slices.
Usage: swarm/sw run M22 swarm/M22/scan_wlines.py <stage> a,h,k,r,t <prime> <h_start> <h_stop> <logfile>"""
import sys, json, time, subprocess
from fractions import Fraction
from pathlib import Path
sys.path.insert(0, 'swarm/X29'); sys.path.insert(0, 'swarm/X13'); sys.path.insert(0, 'swarm/M22')
from parametric_model import ParametricModel
from wline_model import dyG_series
from core_param import pseudo_eliminate
from line_model import poly_str, write_ms
from line_param import answer

L = int(sys.argv[1]); pars = sys.argv[2].split(','); prime = int(sys.argv[3])
h0, h1 = int(sys.argv[4]), int(sys.argv[5]); log = open(sys.argv[6], 'w')


def say(*a):
    print(*a, file=log, flush=True)


M = ParametricModel(L, pars, ['h', 'r'], prime, (), rank=False, relations={})
M.span = False
C = M.ctx; names = list(M.names)
for lev in (1, 2):
    assert not any(M.residual(lev))
for lev in range(3, L + 1):
    last = (lev == L and lev >= 4)
    M.step(lev, last)
    if not last:
        M.eqs.append(dyG_series(M, lev - 3)[lev - 3]); M.eliminate(lev)
eqs0 = [e for e in M.eqs if e]
jh, jr = names.index('h'), names.index('r')
a_, k_, t_ = [Fraction(pars[i]) for i in (0, 2, 4)]
modp = lambda fr: fr.numerator * pow(fr.denominator, -1, prime) % prime
a_, k_, t_ = modp(a_), modp(k_), modp(t_)
say('built', len(eqs0), 'equations at prime', prime)
tag = f'swarm/M22/runs/scanwl_{prime}_{h0}'
bad = []; t0 = time.time(); p1 = str(prime - 1)


def msolve_unit(vs, es):
    write_ms(tag + '.ms', vs, prime, es)
    r = subprocess.run(['taskset', '-c', '12-15', 'timeout', '120', 'msolve', '-f', tag + '.ms', '-o', tag + '.out', '-t', '2', '-g', '1'],
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    ans = answer(Path(tag + '.out').read_text()) if Path(tag + '.out').exists() else ''
    Path(tag + '.out').unlink(missing_ok=True)
    return r.returncode, ans


for hv in range(h0, h1):
    sub = list(C.gens()); sub[jh] = C.constant(hv % prime)
    eqs = [e.compose(*sub) for e in eqs0]; eqs = [e for e in eqs if e]
    rr = C.gen(jr)
    s2 = rr + t_
    Phi = C.constant(a_ * hv * hv % prime) - k_ * (rr - hv)
    if any(e.is_constant() for e in eqs):
        continue
    try:
        core, pivots = pseudo_eliminate(eqs, None, C, names, [jr], set(), verbose=False)
    except Exception as e:
        say('h =', hv, 'pseudo-elimination failed', repr(e)); bad.append((hv, 'fail')); continue
    facs = {}
    for v, P in pivots:
        for g, kk in P.factor()[1]:
            facs[str(g)] = g
    es = [poly_str(e, names) for e in core]
    vs = ['T1', 'T2']
    es.append(poly_str(s2, names, prefix='T1') + '+' + p1); es.append(poly_str(Phi, names, prefix='T2') + '+' + p1)
    for i, (sn, g) in enumerate(sorted(facs.items())):
        es.append(poly_str(g, names, prefix=f'G{i}') + '+' + p1); vs.append(f'G{i}')
    used = sorted({j for e in core for j, d in enumerate(e.degrees()) if d > 0} | {jr})
    vs += [names[j] for j in used][::-1]
    rc, ans = msolve_unit(vs, es)
    if rc != 0 or ans not in ('[1]:', '[1]'):
        bad.append((hv, ans[:80])); say('NON-UNIT LINE h =', hv, 'rc', rc, 'leading', ans[:200], 'pivot factors', sorted(facs))
    for sn, g in facs.items():
        if g.total_degree() == 1 and g.degrees()[jr] == 1:
            d = g.to_dict(); c1 = c0 = 0
            for m, c in d.items():
                if m[jr] == 1:
                    c1 = int(c)
                else:
                    c0 = int(c)
            rv = (-c0) * pow(c1, -1, prime) % prime
            if (rv + t_) % prime == 0 or (a_ * hv * hv - k_ * (rv - hv)) % prime == 0:
                continue
            sub2 = list(C.gens()); sub2[jr] = C.constant(rv)
            e2 = [e.compose(*sub2) for e in eqs]; e2 = [e for e in e2 if e]
            if any(e.is_constant() for e in e2):
                continue
            used2 = sorted({j for e in e2 for j, dd in enumerate(e.degrees()) if dd > 0})
            rc, ans = msolve_unit([names[j] for j in used2][::-1] or ['dummy'], [poly_str(e, names) for e in e2])
            if rc != 0 or ans not in ('[1]:', '[1]'):
                bad.append((hv, rv, ans[:80])); say('NON-UNIT PIVOT SLICE h =', hv, 'r =', rv, 'rc', rc, ans[:200])
        else:
            say('h =', hv, 'non-linear pivot factor (not checked):', sn)
    if (hv - h0) % 25 == 24:
        say('progress h <', hv + 1, 'bad', bad, round(time.time() - t0), 's')
Path(tag + '.ms').unlink(missing_ok=True)
say('DONE prime', prime, 'h range', h0, h1, 'non-unit lines / slices:', bad, 'seconds', round(time.time() - t0))
