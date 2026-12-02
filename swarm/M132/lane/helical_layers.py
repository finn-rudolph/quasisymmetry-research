"""M132: what each layer of the helical system imposes (symmetric case, mod p): L3b alone, L3b + L4, + XI (+ j(0)).
Prints for each the dimension / vdim (msolve, mod 65521, guards C, y, y - w) and the L3b equations themselves."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
from flint import fmpq_mpoly_ctx, fmpq
from qslib import msolve
import sympy as sp
S = json.loads((HERE / 'helical_system.json').read_text())
VX = ('x',) + tuple(S['vars'])
V = tuple(S['vars'])
R = fmpq_mpoly_ctx.get(V, 'degrevlex')
syms = sp.symbols(VX)
loc = dict(zip(VX, syms))


def to_R(s):
    P = sp.Poly(sp.expand(sp.sympify(s.replace('^', '**'), locals=loc)), *syms[1:])
    return R.from_dict({m: fmpq(int(c.p), int(c.q)) for m, c in zip(P.monoms(), P.coeffs())})


E = {k: [f for f in (to_R(s) for s in v) if f != 0] for k, v in S['eqs'].items()}
for f in E['L3b']:
    print('L3b:', sp.factor(sp.sympify(str(f).replace('^', '**'), locals=loc)))
w, y, hF, hFF, omF, lFF, lGG = R.gens()
guards = [hF - y * y + 2 * w * y, y, y - w]
for name, polys in (('L3b', E['L3b']), ('L3b+L4', E['L3b'] + E['L4']), ('L3b+L4+XI', E['L3b'] + E['L4'] + E['XI'])):
    path = HERE / 'runs' / ('layers_%s.ms' % name.replace('+', '_'))
    info = msolve.write_input(str(path), polys, 65521, guards=guards)
    run = msolve.run_msolve(info.path, timeout=300, mode='g2', threads=4)
    a = run.answer
    print('%-10s: %s; vdim %s; leading monomials %s' % (name, run.summary().split(';')[0], a.vdim() if a.ok and not a.is_unit else '-',
                                                     a.leading_monomials()[:12] if a.ok and not a.is_unit else ''))
