"""Referee of M132: dimensions of the layers of the referee's helical system (hel_sys.json), Singular, char 0.
Layer 1: level 3 (H_2: C_3 = 0 identically in x).  Layer 2: + level-4 W-equation (W_11).  Layer 3: + H_3 (all).
Complex form (ii^2 + 1), saturated by y (W != 0).  Symmetric (omG = lFG = 0) and general.
Compare: M132 helical_layers.py (L3b -> 5-dim; + L4 -> 2-dim; + XI -> points)."""
import json, sys
from pathlib import Path
import sympy as sp
from qslib import singular

S = json.loads(Path(sys.argv[1]).read_text())
V = list(S['vars'])


def polys(names, sym):
    out = []
    ii = sp.Symbol('ii')
    syms = sp.symbols(V)
    loc = dict(zip(V, syms))
    for nm in names:
        for k, re, im in S['conds'][nm]:
            e = sp.sympify(re.replace('^', '**'), locals=loc) + ii * sp.sympify(im.replace('^', '**'), locals=loc)
            if sym:
                e = e.subs({loc['omG']: 0, loc['lFG']: 0})
            e = sp.expand(e)
            if e != 0:
                out.append(e)
    return out


L1 = ['H_02', 'H_11', 'H_20']
L2 = L1 + ['W_11']
L3 = sorted(S['conds'])
for sym in (True, False):
    vars_ = [v for v in V if not (sym and v in ('omG', 'lFG'))] + ['ii']
    for nm, layer in (('level 3', L1), ('+ W_11', L2), ('+ H_3 (all)', L3)):
        P = polys(layer, sym) + [sp.Symbol('ii') ** 2 + 1]
        scr = 'LIB "elim.lib";\n' + singular.ring(0, vars_, 'dp') + '\n'
        scr += singular.ideal([sp.Poly(e, *sp.symbols(vars_)) for e in P], variables=vars_, name='I') + '\n'
        scr += 'ideal J = sat(I, y);\nideal G = std(J);\n'
        scr += singular.emit('dim', 'dim(G)') + '\n'
        scr += singular.emit('ngens', 'size(G)') + '\n'
        scr += 'if (dim(G) == 0) { ' + singular.emit('vdim', 'vdim(G)') + ' }\n'
        r = singular.run(scr, timeout=600, max_rss_gb=2.5, cores='12-15')
        if not r.ok:
            print(('sym' if sym else 'gen'), nm, 'FAILED', r.reason, r.errors[:500])
            continue
        print('%s %-14s unknowns %d: dim %s, |std| %s%s' % ('symmetric' if sym else 'general  ', nm, len(vars_) - 1,
              r.values.get('dim'), r.values.get('ngens'),
              (', vdim %s' % r.values['vdim']) if 'vdim' in r.values else ''), flush=True)
