"""Referee of M132: solve the referee's independently derived helical system (hel_sys.json) at ALL constants.
Complex form: every x-coefficient re + ii*im, ii^2 + 1 = 0 (so every point appears twice, ii = +-i).
Guard: y != 0 (W = 4y != 0). No other guard: Q may vanish somewhere (the referee's derivation never divides by Q).
Identities in x are required only for non-constant x(s), i.e. for the non-Killing helical solutions (C = 0 included).
Usage: python solve_helical_indep.py hel_sys.json CHAR OUTDIR [extra guards, e.g. 'y-w']"""
import json, sys
from pathlib import Path
from flint import fmpq_mpoly_ctx
from qslib import msolve

S = json.loads(Path(sys.argv[1]).read_text())
char = int(sys.argv[2])
out = Path(sys.argv[3])
out.mkdir(parents=True, exist_ok=True)
extra = sys.argv[4:]
V = list(S['vars']) + ['ii']
R = fmpq_mpoly_ctx.get(V, 'degrevlex')
G = dict(zip(V, R.gens()))


def P(s):
    if s.strip() == '0':
        return R.constant(0)
    return R.from_dict(_parse(s))


def _parse(s):
    import sympy as sp
    syms = sp.symbols(V)
    p = sp.Poly(sp.sympify(s.replace('^', '**'), locals=dict(zip(V, syms))), *syms)
    from flint import fmpq
    return {m: fmpq(int(c.p), int(c.q)) for m, c in zip(p.monoms(), p.coeffs())}


polys = []
for nm, rows in S['conds'].items():
    for k, re, im in rows:
        e = P(re) + G['ii'] * P(im)
        if e != 0:
            polys.append(e)
polys.append(G['ii'] ** 2 + 1)
guards = [G['y']] + [eval(g, {}, G) for g in extra]
tag = 'hel_indep_%d%s' % (char, ('_' + '_'.join(g.replace('-', 'm').replace('*', '') for g in extra)) if extra else '')
info = msolve.write_input(out / (tag + '.ms'), polys, char, variables=V, guards=guards)
print('input', info.path, 'polys', info.n_polys, 'vars', info.variables, 'sha256', info.sha256)
run = msolve.run_msolve(info.path, timeout=1500, mode='g2', threads=4)
print(run.summary())
ans = run.answer
if not ans.ok:
    print('NO ANSWER:', ans.reason)
    sys.exit(3)
if ans.is_unit:
    print('UNIT IDEAL: no solution with these guards')
else:
    print('vdim', ans.vdim(), '| basis elements', len(ans.basis))
    for b in ans.basis[:40]:
        print('  ', b[:300])
