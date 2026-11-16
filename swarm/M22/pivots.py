"""parametric line model: list candidate pivots (kernel variable occurring only linearly in an equation, with a
coefficient that is a polynomial in the free low parameters only), with the factorised coefficient."""
import sys, json
sys.path.insert(0, 'swarm/M22')
from line_param import build
L = int(sys.argv[1]); pars = sys.argv[2].split(','); free = sys.argv[3].split(','); prime = int(sys.argv[4])
M = build(L, pars, free, prime, verbose=False)
C = M.ctx; names = list(M.names)
npar = [names.index(n) for n in M.free_parameters] + [j for ab in M.pairs for j in ab]
active = sorted({j for e in M.eqs for j, d in enumerate(e.degrees()) if d > 0})
print('equations', len(M.eqs), 'active', [names[j] for j in active])
seen = {}
for ei, e in enumerate(M.eqs):
    d = e.to_dict()
    for j in active:
        if j in npar:
            continue
        if e.degrees()[j] != 1:
            continue
        coef = {}
        ok = True
        for m, c in d.items():
            if m[j] == 1:
                mm = list(m); mm[j] = 0
                if any(v and (i not in npar) for i, v in enumerate(mm)):
                    ok = False; break
                coef[tuple(mm)] = c
        if ok and coef:
            cp = C.from_dict(coef)
            fac = cp.factor()
            key = (names[j], str(fac))
            if key not in seen:
                seen[key] = ei
                print('eq', ei, 'deg', e.total_degree(), 'terms', len(e), 'var', names[j], 'coefficient factors',
                      [(str(g), k) for g, k in fac[1]], 'const', fac[0])
