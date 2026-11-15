"""Exact rational stage-10 high-tail branch, with stage-11 obstruction.

Run from the repository root using:
  swarm/sw run X15 swarm/X15/tail_example.py

Only X15 output is written. Reference equation assembly is imported read-only.
The polynomial-in-amplitude residual is verified independently by sparse
Cartesian differentiation/multiplication as well as by the equation matrix.
"""
from fractions import Fraction
from math import comb, factorial
from pathlib import Path
import json
import sys
import time
from flint import fmpq, fmpq_mat

sys.path.insert(0, 'swarm/X12')
from rational import assemble

def q(x):
    if isinstance(x, fmpq):
        return x
    x = Fraction(x)
    return fmpq(x.numerator, x.denominator)

ZERO = (0, 0, 0)

def clean(p):
    return {m: c for m, c in p.items() if c}

def add(*polys):
    out = {}
    for p in polys:
        for m, c in p.items():
            out[m] = out.get(m, fmpq(0)) + c
    return clean(out)

def scale(p, c):
    return clean({m: q(c)*v for m, v in p.items()})

def deriv(p, i):
    out = {}
    for m, c in p.items():
        if m[i]:
            mm = list(m)
            mm[i] -= 1
            out[tuple(mm)] = c*m[i]
    return out

def mul(p, r):
    out = {}
    for m, c in p.items():
        for n, d in r.items():
            z = tuple(m[i]+n[i] for i in range(3))
            out[z] = out.get(z, fmpq(0)) + c*d
    return clean(out)

def hom(p, degree):
    return {m: c for m, c in p.items() if sum(m) == degree}

def trunc(p, degree):
    return {m: c for m, c in p.items() if sum(m) <= degree}

def lap(p):
    return add(*(deriv(deriv(p, i), i) for i in range(3)))

def dot(a, b):
    return add(*(mul(a[i], b[i]) for i in range(3)))

def grad(p):
    return [deriv(p, i) for i in range(3)]

def adv(a, p):
    return dot(a, grad(p))

def encoded(p):
    return [{'monomial': list(m), 'coefficient': str(c)}
            for m, c in sorted(p.items(), key=lambda mc: (sum(mc[0]), mc[0]))]

def fields(S, X):
    """Exact harmonic reconstruction, checked below by direct Laplacian."""
    free = S.R.harmonic_basis()[2]
    chi, u = {}, [{}, {}, {}]
    for j, col in enumerate(S.cols):
        if not X[j]:
            continue
        if col[0] == 'u':
            u[col[2]][S.R.mons[col[3]]] = X[j]
            continue
        a, b, c = free[col[2]]
        for i in range(a//2+1):
            for k in range(b//2+1):
                n = i+k
                m = (a-2*i, b-2*k, c+2*n)
                fac = Fraction((-1)**n*comb(n, i)*factorial(a)*factorial(b)*factorial(c),
                               factorial(m[0])*factorial(m[1])*factorial(m[2]))
                chi[m] = chi.get(m, fmpq(0)) + q(fac)*X[j]
    return clean(chi), u

def amplitude_residual(S, terms, linear, X0, X1):
    out = [[fmpq(0) for _ in range(S.neq)] for _ in range(3)]
    for (r, c, u), val in terms.items():
        val = q(val)
        out[0][r] += val*X0[c]*X0[u]
        out[1][r] += val*(X1[c]*X0[u] + X0[c]*X1[u])
        out[2][r] += val*X1[c]*X1[u]
    for r, c, val in linear:
        out[0][r] += q(val)*X0[c]
        out[1][r] += q(val)*X1[c]
    out[0][0] -= 1
    return out

def direct_residual(chi0, u0, chi1, u1):
    """Coefficient polynomials at amplitudes 0,1,2, before stage truncation."""
    B0, B1 = grad(chi0), grad(chi1)
    dots = [add(dot(u0, B0), {ZERO: fmpq(-1)}),
            add(dot(u0, B1), dot(u1, B0)), dot(u1, B1)]
    divs = [add(*(deriv(u0[i], i) for i in range(3))),
            add(*(deriv(u1[i], i) for i in range(3))), {}]
    brackets = []
    for amp in range(3):
        b = []
        for i in range(3):
            if amp == 0:
                v = add(adv(u0, B0[i]), scale(adv(B0, u0[i]), -1))
            elif amp == 1:
                v = add(adv(u1, B0[i]), adv(u0, B1[i]),
                        scale(adv(B1, u0[i]), -1), scale(adv(B0, u1[i]), -1))
            else:
                v = add(adv(u1, B1[i]), scale(adv(B1, u1[i]), -1))
            b.append(v)
        brackets.append(b)
    return dots, divs, brackets

def main():
    started = time.time()
    S, terms, linear = assemble(11)
    print('Assembled exact stage 11:', S.neq, S.nunk, flush=True)
    free = S.R.harmonic_basis()[2]
    chi0 = {(0,0,1): q(1), (2,0,0): q('-1/2'), (0,2,0): q(1),
            (0,0,2): q('-1/2'), (1,1,0): q(1), (1,0,1): q(1), (0,1,1): q(-1)}
    u0 = [{ZERO: q(1)}, {}, {ZERO: q(1)}]
    psi = {(9-2*k,2*k,0): q((-1)**k*comb(9,2*k)) for k in range(5)}
    assert not lap(psi)
    h = [deriv(psi,1), scale(deriv(psi,0),-1), {}]
    X0 = [fmpq(0) for _ in range(S.nunk)]
    X1 = X0.copy()
    for j, col in enumerate(S.cols):
        if col[0] == 'chi':
            X0[j] = chi0.get(free[col[2]], fmpq(0))
        else:
            m = S.R.mons[col[3]]
            X0[j] = u0[col[2]].get(m, fmpq(0))
            X1[j] = h[col[2]].get(m, fmpq(0))
    assert fields(S,X0) == (chi0,u0)
    assert not any(amplitude_residual(S,terms,linear,X0,X1)[0])

    rows = [r for r in range(S.neq) if S.rowlev[r] == 10]
    cols = [j for j in range(S.nunk) if S.collev[j] == 10]
    rmap, cmap = {r:i for i,r in enumerate(rows)}, {j:i for i,j in enumerate(cols)}
    A = [[fmpq(0) for _ in cols] for _ in rows]
    for (r,c,u), val in terms.items():
        if r not in rmap:
            continue
        if c in cmap:
            A[rmap[r]][cmap[c]] += q(val)*X0[u]
        if u in cmap:
            A[rmap[r]][cmap[u]] += q(val)*X0[c]
    for r,c,val in linear:
        if r in rmap and c in cmap:
            A[rmap[r]][cmap[c]] += q(val)
    source = amplitude_residual(S,terms,linear,X0,X1)[1]
    augmented = fmpq_mat([a+[-source[r]] for a,r in zip(A,rows)])
    rr, rank = augmented.rref()
    pivots = []
    for i in range(rank):
        j = next(j for j in range(len(cols)+1) if rr[i,j])
        assert j < len(cols), 'Inconsistent level-10 correction'
        pivots.append(j)
        X1[cols[j]] = rr[i,len(cols)]
    assert rank == 171
    print('Level-10 symbol rank:', rank, 'free coordinates:', len(cols)-rank, flush=True)

    amp = amplitude_residual(S,terms,linear,X0,X1)
    for d in range(3):
        assert not any(amp[d][r] for r in range(S.neq) if S.rowlev[r] <= 10)
    chi1,u1 = fields(S,X1)
    assert not lap(chi0) and not lap(chi1)
    dots,divs,brackets = direct_residual(chi0,u0,chi1,u1)
    for d in range(3):
        assert not trunc(dots[d],9)
        assert not trunc(divs[d],8)
        assert not any(trunc(p,8) for p in brackets[d])
        # Independent all-row comparison through stage 11.
        for r,(kind,lev,comp,mi) in enumerate(S.rows):
            p = dots[d] if kind=='dot' else divs[d] if kind=='div' else brackets[d][comp]
            assert amp[d][r] == p.get(S.R.mons[mi],fmpq(0))

    # The complete level-11 compatibility row: Delta(d_z e_dot+e_br,z).
    phi_cop = [hom(lap(add(deriv(hom(dots[d],10),2), hom(brackets[d][2],9))),7)
               for d in range(3)]
    assert not phi_cop[0] and not phi_cop[2]
    assert phi_cop[1], 'Chosen branch has no stage-11 obstruction; change free correction.'
    B0,B1 = grad(chi0),grad(chi1)
    F0 = dot(B0,B0)
    F1 = scale(dot(B0,B1),2)
    phi_direct = hom(lap(add(adv(u0,F1),adv(u1,F0))),7)
    assert phi_direct == phi_cop[1]
    G0 = adv(B0,F0)
    df,dg = grad(F0),grad(G0)
    b0 = [p.get(ZERO,q(0)) for p in B0]
    a = [p.get(ZERO,q(0)) for p in df]
    b = [p.get(ZERO,q(0)) for p in dg]
    W = sum(a[i]*(b[(i+1)%3]*b0[(i+2)%3]-b[(i+2)%3]*b0[(i+1)%3]) for i in range(3))
    assert G0[ZERO] == -2 and W == -24
    selected = next(iter(sorted(phi_direct.items())))
    retained_u_nonzero = any(hom(p,8) for p in u1)
    assert retained_u_nonzero
    killing_derivative = add(deriv(chi1,0),deriv(chi1,2))
    assert killing_derivative[(0,8,1)] == -9
    result = {
        'evidence': 'Exact rational arithmetic; analytic curve, not a germ',
        'parameter': 't real; chi=chi0+t*chi1, u=u0+t*u1',
        'chi0': encoded(chi0), 'u0': [encoded(p) for p in u0],
        'psi9': encoded(psi), 'chi1': encoded(chi1), 'u1': [encoded(p) for p in u1],
        'G0': str(G0[ZERO]), 'W0': str(W), 'strain0': '0 for every t',
        'stage10_all_amplitude_coefficients_zero': True,
        'independent_sparse_equation_check': True,
        'level10_symbol_rank': rank, 'level10_symbol_nullity': len(cols)-rank,
        'level10_pivot_columns_local': pivots,
        'level10_free_correction_coordinates': 'all zero',
        'stage11_phi7_linear_coefficient': encoded(phi_direct),
        'magnetic_symmetry_obstruction': {
            'low_order_Killing_algebra': 'span((1,0,1)); H has distinct eigenvalues 0,+sqrt(6),-sqrt(6)',
            'K0_grad_chi1_selected_monomial': [0,8,1],
            'K0_grad_chi1_selected_coefficient': str(killing_derivative[(0,8,1)]),
        },
        'selected_obstruction': {'monomial':list(selected[0]), 'coefficient':str(selected[1]),
                                 'equation': 'coefficient * t = 0'},
        'scope': 'Stage 10 exact for every t. For t!=0 retained u is not Killing and chi10 has no nonzero Euclidean Killing symmetry; strain0 remains zero. No stage-11 extension for t!=0, whatever the new coefficients. No quasisymmetric germ claim.',
        'seconds': round(time.time()-started,3),
    }
    path = Path('swarm/X15/runs/tail_example.json')
    path.write_text(json.dumps(result,indent=2)+'\n')
    print('G0,W0:',G0[ZERO],W,flush=True)
    print('Selected Phi7 coefficient:',selected,flush=True)
    print('Nonzero Phi7 coefficients:',len(phi_direct),flush=True)
    print('EXACT TAIL BRANCH CERTIFICATE PASSED', path, 'seconds',round(time.time()-started,3),flush=True)

if __name__=='__main__':
    main()
