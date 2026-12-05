"""fork C: the o = 4 faces with a, l both nonzero, redone with the K0 dependence kept.

The lane writes lFG = ((4-o)K/c - o omG)/2 (angular_system.reduce_dim); at o = 4 this sets K0 = 2 lFG + 4 omG = 0.
DB, DB2 contain K (o-4) a^3 l^2 terms; with K = kt/(4-o), kt = c K0 (free at o = 4) they become -4 kt a^3 l^2 and
-2 kt a^3 l^2.  Same rows as the lane's angular_gb.py four_* modes (W,B,B2,Z,DW,DB,DB2,DZ), kt an extra variable.
Groebner basis by Singular (qslib.singular.run, fail closed) and, independently, by sympy."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
import sympy as s
from qslib import singular as sg
from angular_system import angular, w, a, l, f, j, o, K

kt, z = s.symbols('kt zz')
fs = angular('review', 5, 2)
keys = ['W', 'B', 'B2', 'Z', 'DW', 'DB', 'DB2', 'DZ']


def fixed(v):
    u = s.cancel(v.subs(K, kt / (4 - o)))
    u = s.factor(u)
    assert s.denom(u).free_symbols <= set(), u
    return s.expand(u.subs(o, 4))


def prim(x, var):
    return s.Poly(s.cancel(x).as_numer_denom()[0], *var).clear_denoms()[1].primitive()[1].as_expr()


def run(name, sub, guard, var):
    vals = [s.expand(fixed(fs[k]).subs(sub)) for k in keys]
    var = var + [z]
    print(name, 'rows with kt:', [k for k, v in zip(keys, vals) if v.has(kt)], flush=True)
    pol = [prim(v, var) for v in vals if v != 0] + [prim(guard * z - 1, var)]
    names = list(map(str, var))
    body = [sg.ring(0, names), sg.ideal(pol, names), 'option(redSB); ideal G=std(I);',
            sg.emit('basis', 'G'), sg.emit('dim', 'dim(G)')]
    ret = sg.run('\n'.join(body), timeout=600, max_rss_gb=0.8)
    if not ret.ok:
        print('unfinished', ret.reason, flush=True)
        raise SystemExit(3)
    print(name, 'Singular: dim', ret.values['dim'], 'basis', ret.values['basis'][:600], flush=True)
    # second engine, evidence only: sympy Groebner basis modulo a prime
    gb = s.groebner(pol, *var, order='grevlex', modulus=1000003)
    print(name, 'sympy mod 1000003:', list(gb.exprs)[:4], flush=True)


run('o=4 triple tie p=2, delta=1 (l=1, a j != 0, f=0) with kt', {l: 1, f: 0}, a * j, [w, a, j, kt])
run('o=4 speed-centre tie (l=1, j=0, a != 0, f=0) with kt', {l: 1, f: 0, j: 0}, a, [w, a, kt])
# controls: kt = 0 reproduces the lane's four_triple / four_la
run('control four_triple (kt=0)', {l: 1, f: 0, kt: 0}, a * j, [w, a, j])
print('complete', flush=True)
