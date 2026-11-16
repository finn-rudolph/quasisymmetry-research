"""M22: sweep of zero-strain second jets (a,h,k,r,-r): stage-L invariant model + line conditions, msolve mod p.
For each slice: leading ideal of the base ideal, and unit tests for T*alpha_y - 1, T*alpha_z - 1
(alpha_y = ux_110, alpha_z = ux_101: the quadratic part of u is determined by them).
Usage: swarm/sw run M22 swarm/M22/sweep_line.py <stage> <prime> <tag> a,h,k,r [a,h,k,r ...]
"""
import sys, json, time
from pathlib import Path
sys.path.insert(0, 'swarm/M22')
from line_model import build, u2_coords, poly_str, write_ms, run_msolve


def answer(txt):
    return ''.join(l for l in txt.splitlines() if not l.startswith('#')).replace(' ', '')


def run_slice(L, prime, tag, pars, seconds=150, tests=('base', 'ux_110', 'ux_101')):
    ts = time.time()
    M = build(L, pars, prime, verbose=False)
    names = list(M.names)
    u2 = u2_coords(M)
    W = M.ranktwo()
    active = sorted(set(j for e in M.eqs for j, d in enumerate(e.degrees()) if d > 0))
    base = [poly_str(e, names) for e in M.eqs]
    res = dict(pars=pars, stage=L, prime=prime, equations=len(M.eqs), active=[names[j] for j in active],
               build_seconds=round(time.time() - ts, 2), W=str(W),
               alpha_y=str(u2['ux_110']), alpha_z=str(u2['ux_101']), tests={})
    stem = f'swarm/M22/runs/{tag}_p{prime}_L{L}'
    for k in tests:
        g = None if k == 'base' else (W if k == 'W' else u2[k])
        if g is not None and (not g or g.is_constant()):
            res['tests'][k] = dict(skipped='constant ' + str(g))
            continue
        eqs = list(base); used = set(active)
        if g is not None:
            eqs.append(poly_str(g, names, prefix='T') + '+' + str(prime - 1))
            used |= set(j for j, d in enumerate(g.degrees()) if d > 0)
        vs = (['T'] if g is not None else []) + [names[j] for j in sorted(used)][::-1]
        src = f'{stem}_{k}.ms'
        write_ms(src, vs, prime, eqs)
        rc, sec, txt = run_msolve(src, f'{stem}_{k}.answer.txt', seconds)
        a = answer(txt)
        res['tests'][k] = dict(returncode=rc, seconds=round(sec, 2), unit=(a in ('[1]:', '[1]')),
                               leading=a[:300])
        Path(src).unlink(missing_ok=True)
        Path(f'{stem}_{k}.answer.txt').unlink(missing_ok=True)
    return res


if __name__ == '__main__':
    L = int(sys.argv[1]); prime = int(sys.argv[2]); tag = sys.argv[3]
    out = []
    for i, s in enumerate(sys.argv[4:]):
        a, h, k, r = s.split(',')
        pars = [a, h, k, r, str(-__import__('fractions').Fraction(r))]
        try:
            res = run_slice(L, prime, f'{tag}{i}', pars)
        except Exception as e:                                   # report, do not hide
            res = dict(pars=pars, error=repr(e))
        out.append(res)
        t = res.get('tests', {})
        print(json.dumps(dict(pars=pars, W=res.get('W'), eqs=res.get('equations'), nact=len(res.get('active', [])),
                              base=t.get('base', {}).get('leading'),
                              ay_unit=t.get('ux_110', {}).get('unit', t.get('ux_110')),
                              az_unit=t.get('ux_101', {}).get('unit', t.get('ux_101')),
                              secs=[t[k].get('seconds') for k in t], err=res.get('error'))), flush=True)
    Path(f'swarm/M22/runs/sweep_{tag}_p{prime}_L{L}.json').write_text(json.dumps(out, indent=1))
