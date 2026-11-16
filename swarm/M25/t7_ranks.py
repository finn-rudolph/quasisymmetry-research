"""Stage-by-stage linear structure at random lower jets (complexified, mod p).  At each stage w the equations of
stage w are linear in the stage-w jets: print #unknowns, #equations, rank, rank of the augmented matrix."""
import sys, time, random
from tower import *
L = int(sys.argv[1]) if len(sys.argv) > 1 else 7
p = int(sys.argv[2]) if len(sys.argv) > 2 else 2147483629
seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
random.seed(seed)
t0 = time.time()
R, S, gens = generators(L)
eqs = prolong(R, gens, L)
M = Mod(R, p)
print('built', time.time() - t0, 'vars', len(R.names), flush=True)
vals = {}
for s in range(2, L + 1):
    tv = stage_vars(R, s)
    E = eqs.get(s, [])
    if not E:
        for i in tv:
            vals[i] = random.randrange(1, p)
        print('stage', s, ': %d unknowns free (no equations)' % len(tv)); continue
    rows = []; names = []
    for nm, f in E:
        fm = M.conv(f)
        # substitute the lower values: coefficients of the top variables and the constant
        row = []
        sub = {R.names[i]: v for i, v in vals.items()}
        rest = fm
        for i in tv:
            c = fm.derivative(i)
            cv = c.subs(sub)
            assert cv.is_constant(), (nm, R.names[i])
            row.append(int(cv.coefficient(0)) if not cv.is_zero() else 0)
        zero_top = dict(sub); zero_top.update({R.names[i]: 0 for i in tv})
        c0 = fm.subs(zero_top)
        assert c0.is_constant()
        row.append(int(c0.coefficient(0)) if not c0.is_zero() else 0)
        rows.append(row); names.append(nm)
    A = nmod_mat(len(rows), len(tv), [r[j] for r in rows for j in range(len(tv))], p)
    Ab = nmod_mat(len(rows), len(tv) + 1, [x for r in rows for x in r], p)
    rk, rkb = A.rank(), Ab.rank()
    print('stage', s, ': unknowns', [R.names[i] for i in tv], '\n     equations', names, '\n     rank', rk, 'augmented', rkb,
          '-> free top jets', len(tv) - rk, ', consistent' if rk == rkb else ', INCONSISTENT at this random lower point', flush=True)
    if rk != rkb:
        print('     stop: the lower jets must satisfy compatibility conditions'); break
    # pick a random solution: particular + random kernel
    X = Ab.rref()[0]
    # solve by hand: free variables random
    Rr, rank = A.rref() if isinstance(A.rref(), tuple) else (A.rref(), rk)
    Rb = Ab.rref()[0] if isinstance(Ab.rref(), tuple) else Ab.rref()
    tab = Rb.tolist()
    piv = []
    for r in range(rk):
        for j in range(len(tv)):
            if int(tab[r][j]) != 0:
                piv.append(j); break
    sol = [None] * len(tv)
    for j in range(len(tv)):
        if j not in piv:
            sol[j] = random.randrange(1, p)
    for r, j in enumerate(piv):
        v = int(tab[r][len(tv)])
        acc = (-v) % p          # row: x_j + sum free coef * x_f + c = 0
        for f_ in range(len(tv)):
            if f_ not in piv:
                acc = (acc - int(tab[r][f_]) * sol[f_]) % p
        sol[j] = acc
    for i, v in zip(tv, sol):
        vals[i] = v
print('time', time.time() - t0)
