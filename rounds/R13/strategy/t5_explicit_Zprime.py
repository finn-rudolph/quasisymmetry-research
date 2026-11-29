"""R13 strategy test T5: an explicit curve containing the exceptional set Z' of M112's stage-15 (ii-a) certificate.

M112's certificate holds at (rho, gamma) with rho*gamma != 0 where rank A(rho, gamma) >= n - nu (the upper bound on
A_O holds everywhere).  Here the FULL matrix A (generic.coefficient_matrix, the experiment's multipliers) is reduced
by the experiment's fraction-free elimination over Z[rho, gamma] (pivot_full.c, a copy of parameter_rank.c that
prints pivots and divided contents) along a schedule chosen mod 32003 at the test point (7, 5).  At a point where no
printed polynomial vanishes, rank A >= the number of steps.  If that number is n - nu, Z' lies in the union of the
zero sets of the printed polynomials' irreducible factors (besides rho*gamma = 0).  Prints those factors.

usage: swarm/sw run ORCH rounds/R13/strategy/t5_explicit_Zprime.py OUTDIR
"""
import math, re, subprocess, sys, time
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'swarm/M112/astra'))
import generic, verify
import sympy

outdir = Path(sys.argv[1]); outdir.mkdir(parents=True, exist_ok=True)
t0 = time.time()
case = 'ii-a'
point_polys, variables = verify.point_polynomials(case)
mult = verify.choose_multipliers(point_polys, variables, case)
system, params, variables = generic.coefficient_system(case)
rows, coeffs, index = generic.coefficient_matrix(system, mult)
values = [generic.sample_value(c, [7, 5]) for c in coeffs]
print(f'A: {len(rows)} rows, {len(index)} columns; built in {time.time() - t0:.0f} s', flush=True)
t1 = time.time()
schedule = generic.pivot_schedule(rows, values)
print(f'schedule mod 32003 at (7, 5): {len(schedule)} steps (rank of A there); n - nu = {len(index) - 581}; '
      f'{time.time() - t1:.0f} s', flush=True)
used = sorted({c for row in rows for c in row.values()})
label = {c: i for i, c in enumerate(used)}
ncols = 1 + max(j for row in rows for j in row)
den = math.lcm(*(v.denominator for i in used for v in coeffs[i].values()))
data = [f"{len(rows)} {ncols} {len(used)} {len(params)} {len(schedule)}"]
for i in used:
    data.append('+'.join(str(int(c * den)) + ''.join(f'*{v}^{k}' for v, k in zip('ABC', e) if k)
                         for e, c in coeffs[i].items()).replace('+-', '-'))
for row in rows:
    data.append(str(len(row)) + ' ' + ' '.join(f'{j} {label[c]}' for j, c in row.items()))
data.extend(f'{i} {j}' for i, j in schedule)
exe = outdir / 'pivot_full'
subprocess.run(['cc', '-O2', '-fopenmp', str(HERE / 'pivot_full.c'), '-lflint', '-lgmp', '-o', str(exe)], check=True)
t2 = time.time()
r = subprocess.run([str(exe)], input='\n'.join(data), capture_output=True, text=True)
out = r.stdout.splitlines()
(outdir / 'pivot_full_out.txt').write_text(r.stdout)
print(f'pivot_full exit {r.returncode}, {time.time() - t2:.0f} s; {out[-1] if out else ""}', flush=True)
polys = Counter()
npiv = 0
for line in out:
    if line.startswith('PIVOT'):
        npiv += 1
        polys[line.split(' ', 2)[2]] += 1
    elif line.startswith('CONTENT'):
        polys[line.split(' ', 1)[1]] += 1
print(f'{npiv} pivots; {len(polys)} distinct pivot/content polynomials', flush=True)
A, B = sympy.symbols('A B')   # A = rho (p), B = gamma (g)
factors = Counter()
for s in polys:
    expr = sympy.sympify(s.replace('^', '**'), locals={'A': A, 'B': B})
    if expr.is_number:
        continue
    _, fl = sympy.factor_list(expr)
    for f, m in fl:
        if f.free_symbols:
            f = sympy.Poly(f, A, B)
            f = f.monic() if f.LC() < 0 else f   # normalise sign
            factors[sympy.Poly(f, A, B).as_expr()] += 1
print(f'{len(factors)} distinct irreducible factors (A = rho, B = gamma):', flush=True)
for f, m in sorted(factors.items(), key=lambda t: (sympy.Poly(t[0], A, B).total_degree(), str(t[0]))):
    P = sympy.Poly(f, A, B)
    print(f'  deg {P.total_degree()} (rho {P.degree(A)}, gamma {P.degree(B)}), {len(P.terms())} terms, '
          f'occurs {m}x: {str(f)[:200]}', flush=True)
print(f'total {time.time() - t0:.0f} s', flush=True)
