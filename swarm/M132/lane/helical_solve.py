"""M132: solve the helical-axis system (helical_system.json) at ALL constants with msolve.
Unknowns w, y, hF, hFF, omF, lFF, lGG (7). Equations: the x-coefficients of L3b, L4, XI (each is a polynomial over Q
times 1 or i), plus j(0) = 0 (J = 0 at the symmetry point; added with --sym). Guards (assumed non-zero):
C = hF - y^2 + 2 w y (= KC1; C = 0 is the Killing case), y (= gam), y - w (= 2 bet).
Usage: python helical_solve.py CHAR [--sym] [--mode g2|solve|g1] [--timeout S] [--threads N] [--target EXPR]
Writes lane/runs/helical_<char>[_sym].ms and prints the answer (vdim, basis head).
"""
import argparse, json, sys
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
from qslib import msolve
import sympy as sp

ap = argparse.ArgumentParser()
ap.add_argument('char', type=int)
ap.add_argument('--sym', action='store_true')
ap.add_argument('--mode', default='g2')
ap.add_argument('--timeout', type=int, default=600)
ap.add_argument('--threads', type=int, default=4)
ap.add_argument('--target', default=None)
ap.add_argument('--noguard', default='', help='comma list of guards to drop: C,y,bet')
ap.add_argument('--extra', default=None, help='an extra equation (python expression in the unknowns)')
ap.add_argument('--system', default='helical_system.json')
ap.add_argument('--complex', action='store_true', help='equations re + ii*im with ii^2 + 1 = 0 (valid over C when an x-coefficient has both parts)')
args = ap.parse_args()
S = json.loads((HERE / args.system).read_text())
VX = ('x',) + tuple(S['vars'])
V = tuple(S['vars']) + (('ii',) if args.complex else ())
R = fmpq_mpoly_ctx.get(V, 'degrevlex')
syms = sp.symbols(VX)
loc = dict(zip(VX, syms))


def to_R(s, x0=None):
    e = sp.sympify(s.replace('^', '**'), locals=loc)
    if x0 is not None:
        e = e.subs(syms[0], x0)
    P = sp.Poly(sp.expand(e), *syms[1:])
    pad = (0,) * (len(V) - len(S["vars"]))
    return R.from_dict({tuple(m) + pad: fmpq(int(c.p), int(c.q)) for m, c in zip(P.monoms(), P.coeffs())})


polys = []
if args.complex:
    ii = R.gens()[-1]
    polys.append(ii * ii + 1)
    for k, prs in S['pairs'].items():
        for re_, im_ in prs:
            f = to_R(re_) + ii * to_R(im_)
            if f != 0:
                polys.append(f)
else:
    for k, eqs in S['eqs'].items():
        for s in eqs:
            f = to_R(s)
            if f != 0:
                polys.append(f)
if args.sym:
    if args.complex:
        f = to_R(S['j_num'][0], 0) + R.gens()[-1] * to_R(S['j_num'][1], 0)
        polys.append(f)
        print('j(0) added (complex form)')
    else:
      for s in S['j_num']:
        f = to_R(s, 0)
        if f != 0:
            polys.append(f)
            print('j(0) part added: %d terms' % len(f))
w, y, hF, hFF, omF, lFF, lGG = R.gens()[:7]
RG = dict(zip(V, R.gens()))
G = {'C': hF - y * y + 2 * w * y, 'y': y, 'bet': y - w}
drop = set(filter(None, args.noguard.split(',')))
guards = [g for k, g in G.items() if k not in drop]
if args.extra:
    polys.append(eval(args.extra, {}, dict(zip(V, R.gens()))))
target = None
if args.target:
    target = eval(args.target, {}, dict(zip(V, R.gens())))
runs = HERE / 'runs'
runs.mkdir(exist_ok=True)
path = runs / ('helical%s%s_%d%s%s%s%s.ms' % ('_gen' if 'general' in args.system else '', '_cx' if args.complex else '', args.char,
                                          '_sym' if args.sym else '', '_t' if target is not None else '',
                                          ('_ng' + ''.join(sorted(drop))) if drop else '', '_extra' if args.extra else ''))
info = msolve.write_input(str(path), polys, args.char, guards=guards, target=target)
print('wrote %s: %d polys, variables %s, sha256 %s' % (path, info.n_polys, info.variables, info.sha256[:12]))
run = msolve.run_msolve(info.path, timeout=args.timeout, mode=args.mode, threads=args.threads)
print(run.summary())
ans = run.answer
if not ans.ok:
    print('NO ANSWER:', ans.reason)
    sys.exit(3)
if target is not None:
    print('target in radical (unit):', ans.is_unit)
else:
    print('unit ideal:', ans.is_unit)
    if not ans.is_unit:
        print('vdim:', ans.vdim())
        lm = ans.leading_monomials()
        print('leading monomials (first 30):', lm[:30])
