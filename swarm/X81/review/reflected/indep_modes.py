"""Referee's independent recursion for angular strain modes on a (reflected) class-T field.

Written from scratch (X81 referee, part C).  Only the original equations are used:
  v = e^{lam phi} (a, b, c) in the orthonormal cylindrical frame (R, phi, z), R = 1 + x, z = y,
  div v = 0 and (sym D v) B = 0 with B = (s_z, 1, -s_R), s = d W,
  normalized GS for s:  s_RR - s_R/R + s_zz + U(s)(1 + |grad s|^2) + R^2 P(s) = 0,
with U, P arbitrary power series.  W = (ell x^2 + y^2)/2 + higher (even in y if --reflected).
Strain components (standard cylindrical formulas):
  S_RR = a_x, S_zz = c_y, S_Rz = (a_y + c_x)/2, S_pp = (lam b + a)/R,
  S_Rp = (b_x - b/R + lam a/R)/2, S_pz = (b_y + lam c/R)/2.
Jordan option (lam = 0): v = (a, b + alpha R phi, c + beta phi), i.e. the phi-derivative of the
components is (0, alpha R, beta) instead of lam*(a, b, c).

The recursion solves degree by degree for the fresh unknowns (numeric coefficient matrix), keeps
leftover unknowns as symbols, eliminates symbols that later appear linearly with a numeric
coefficient, and records every remaining consistency condition (the necessary equations).
"""
import argparse, sys, time
import sympy as sp

def P_add(*ps):
    out = {}
    for p in ps:
        for k, v in p.items():
            out[k] = out.get(k, 0) + v
    return out

def P_scale(p, c):
    return {k: c * v for k, v in p.items()}

def P_mul(p, q, D):
    out = {}
    for (i, j), u in p.items():
        for (k, l), v in q.items():
            if i + j + k + l <= D:
                out[(i + k, j + l)] = out.get((i + k, j + l), 0) + u * v
    return out

def P_dx(p):
    return {(i - 1, j): i * v for (i, j), v in p.items() if i > 0}

def P_dy(p):
    return {(i, j - 1): j * v for (i, j), v in p.items() if j > 0}

def P_hom(p, k):
    return {key: v for key, v in p.items() if sum(key) == k}

def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--ell', default='3'); ap.add_argument('--d', default='2')
    ap.add_argument('--lam', default='1/2', help="angular exponent lambda (sympy expression, may use I)")
    ap.add_argument('--u', default='1'); ap.add_argument('--w', default='1/3')
    ap.add_argument('--jordan', action='store_true', help='lam=0 with Killing source alpha d_phi + beta d_z')
    ap.add_argument('--hjordan', action='store_true', help='lam=i with horizontal Killing source (not used)')
    ap.add_argument('--reflected', action='store_true')
    ap.add_argument('--tilt', default='0', help='mixed Hessian coefficient b of W (only without --reflected)')
    ap.add_argument('--n', type=int, default=6, help='last mode degree')
    ap.add_argument('--real', action='store_true', help='real flux and profiles; mode split into real and imaginary parts')
    a = ap.parse_args(argv)
    ell, d, lam = sp.sympify(a.ell), sp.sympify(a.d), sp.sympify(a.lam)
    u0, w0 = sp.sympify(a.u), sp.sympify(a.w)
    tilt = sp.sympify(a.tilt)
    D = a.n + 2
    Ri = {(k, 0): sp.Integer(-1) ** k for k in range(D + 1)}   # 1/R
    Rr = {(0, 0): 1, (1, 0): 1}
    R2 = {(0, 0): 1, (1, 0): 2, (2, 0): 1}
    sym_count = [0]
    pending = []
    def fresh(prefix):
        sym_count[0] += 1
        s = sp.Symbol(f'{prefix}{sym_count[0]}', real=True) if a.real else sp.Symbol(f'{prefix}{sym_count[0]}')
        return s
    W = {(2, 0): ell / 2, (0, 2): sp.Rational(1, 2), (1, 1): tilt}
    A, Bm, C = {}, {}, {}
    U, Pp = {}, {}   # profile coefficients U_k, P_k
    alpha = beta = 0
    if a.jordan or a.hjordan:
        if a.real:
            ar_, ai_, br_, bi_ = sp.symbols('alpha_r alpha_i beta_r beta_i', real=True)
            alpha, beta = ar_ + sp.I * ai_, br_ + sp.I * bi_
            source_unk = [ar_, ai_, br_, bi_]
        else:
            alpha, beta = sp.Symbol('alpha'), sp.Symbol('beta')
            source_unk = [alpha, beta]
    residuals = []
    subs_all = {}
    def apply(sub):
        nonlocal W, A, Bm, C, alpha, beta
        for store in (W, A, Bm, C, U, Pp):
            for k in list(store):
                store[k] = sp.expand(sp.sympify(store[k]).subs(sub))
        for i in range(len(residuals)):
            residuals[i] = sp.expand(sp.sympify(residuals[i]).subs(sub))
        if a.jordan or a.hjordan:
            alpha = sp.expand(sp.sympify(alpha).subs(sub)); beta = sp.expand(sp.sympify(beta).subs(sub))
        for k in list(subs_all):
            subs_all[k] = sp.expand(subs_all[k].subs(sub))
        subs_all.update(sub)
    def equations(k):
        """GS at degree k-2 and the four mode equations at degree k-1."""
        s = P_scale(W, d)
        sx, sy = P_dx(s), P_dy(s)
        grad2 = P_add(P_mul(sx, sx, D), P_mul(sy, sy, D))
        one_g = P_add({(0, 0): 1}, grad2)
        Us, Ps = {}, {}
        spow = {(0, 0): 1}
        for j in range(D // 2 + 1):
            if j in U: Us = P_add(Us, P_scale(spow, U[j]))
            if j in Pp: Ps = P_add(Ps, P_scale(spow, Pp[j]))
            spow = P_mul(spow, s, D)
        gs = P_add(P_dx(sx), P_dy(sy), P_scale(P_mul(Ri, sx, D), -1), P_mul(Us, one_g, D), P_mul(R2, Ps, D))
        eqs = [v for key, v in sorted(P_hom(gs, k - 2).items())] if k >= 2 else []
        # strain
        Bv = (sy, {(0, 0): 1}, P_scale(sx, -1))
        ax, ay, cx, cy = P_dx(A), P_dy(A), P_dx(C), P_dy(C)
        if a.jordan:
            dphi_a, dphi_b, dphi_c = {}, P_scale(Rr, alpha), {(0, 0): beta}
        elif a.hjordan:
            # source = alpha*(1, i, 0) + beta*(i z, -z, -i R) times e^{i phi} (horizontal translation, rotation)
            kR = {(0, 0): alpha, (0, 1): sp.I * beta}
            kp = {(0, 0): sp.I * alpha, (0, 1): -beta}
            kz = {(0, 0): -sp.I * beta, (1, 0): -sp.I * beta}
            dphi_a = P_add(P_scale(A, lam), kR); dphi_b = P_add(P_scale(Bm, lam), kp); dphi_c = P_add(P_scale(C, lam), kz)
        else:
            dphi_a, dphi_b, dphi_c = P_scale(A, lam), P_scale(Bm, lam), P_scale(C, lam)
        SRR, Szz = ax, cy
        SRz = P_scale(P_add(ay, cx), sp.Rational(1, 2))
        Spp = P_mul(Ri, P_add(dphi_b, A), D)
        SRp = P_scale(P_add(P_dx(Bm), P_scale(P_mul(Ri, Bm, D), -1), P_mul(Ri, dphi_a, D)), sp.Rational(1, 2))
        Spz = P_scale(P_add(P_dy(Bm), P_mul(Ri, dphi_c, D)), sp.Rational(1, 2))
        S = [[SRR, SRp, SRz], [SRp, Spp, Spz], [SRz, Spz, Szz]]
        div = P_add(ax, P_mul(Ri, A, D), P_mul(Ri, dphi_b, D), cy)
        rows = [div]
        for i in range(3):
            rows.append(P_add(*[P_mul(S[i][j], Bv[j], D) for j in range(3)]))
        for r in rows:
            eqs += [v for key, v in sorted(P_hom(r, k - 1).items())]
        return eqs
    t0 = time.time()
    carry = []
    for k in range(0, a.n + 1):
        unk = carry; carry = []
        for store, name in ((A, 'a'), (Bm, 'b'), (C, 'c')):
            for i in range(k + 1):
                if a.real:
                    re_, im_ = sp.Symbol(f'{name}{k}_{i}r', real=True), sp.Symbol(f'{name}{k}_{i}i', real=True)
                    store[(k - i, i)] = re_ + sp.I * im_; unk += [re_, im_]
                else:
                    sy_ = sp.Symbol(f'{name}{k}_{i}')
                    store[(k - i, i)] = sy_; unk.append(sy_)
        if k >= 3:
            for i in range(k + 1):
                if a.reflected and i % 2: continue
                sy_ = sp.Symbol(f'W{k}_{i}', real=True); W[(k - i, i)] = sy_; unk.append(sy_)
            g = k - 2
            if g % 2 == 0:
                sy_ = sp.Symbol(f'sig{g//2}', real=True); U[g // 2] = sy_ - Pp.get(g // 2, 0); unk.append(sy_)
            else:
                j = g // 2; sy_ = sp.Symbol(f'P{j}', real=True); old = U[j] + Pp.get(j, 0)
                Pp[j] = sy_; U[j] = sp.expand(old - sy_); unk.append(sy_)
        if k == 2:
            # GS at degree 0 fixes sig0 = U0 + P0
            s0 = sp.Symbol('sig0', real=True); U[0] = s0; unk.append(s0)
        eqs = equations(k)
        if k == 1:
            eqs += [A[(1, 0)] - u0, (A[(0, 1)] + C[(1, 0)]) / 2 - w0]
            if a.hjordan:
                eqs += [A[(0, 0)], C[(0, 0)]]
        eqs = [sp.expand(e) for e in eqs]
        if a.real:
            split = []
            for e in eqs:
                r_, i_ = e.as_real_imag()
                split += [sp.expand(r_), sp.expand(i_)]
            eqs = split
        eqs = [e for e in eqs if e != 0]
        if not eqs:
            carry = unk; continue
        if (a.jordan or a.hjordan) and k == 1:
            unk += source_unk
        M, rhs = sp.linear_eq_to_matrix(eqs, unk)
        bad = [x for x in M.free_symbols if x not in unk]
        if bad:
            print('nonnumeric matrix at step', k, bad); sys.exit(3)
        aug = M.row_join(sp.eye(M.rows))
        Rm, piv = aug.rref()
        rank = len([p for p in piv if p < M.cols])
        sol = {}
        free = [j for j in range(M.cols) if j not in piv]
        newsyms = {}
        for j in free:
            t = fresh('t'); newsyms[unk[j]] = t; pending.append(t)
        for i, p in enumerate(piv):
            if p >= M.cols: break
            val = (Rm[i, M.cols:] * rhs)[0]
            val -= sum(Rm[i, j] * newsyms[unk[j]] for j in free)
            sol[unk[p]] = sp.expand(val)
        sol.update(newsyms)
        for i in range(rank, M.rows):
            r = sp.expand((Rm[i, M.cols:] * rhs)[0])
            if r != 0: residuals.append(r)
        apply(sol)
        # eliminate pending symbols appearing linearly with numeric coefficient
        changed = True
        while changed:
            changed = False
            for i, r in enumerate(residuals):
                r = sp.sympify(r)
                if r == 0: continue
                for t in sorted(r.free_symbols, key=lambda z: z.name):
                    if t.name.startswith(('alpha', 'beta')) and not (a.jordan or a.hjordan): continue
                    pr = sp.Poly(r, t)
                    if pr.degree() == 1 and pr.coeffs()[0].is_number:
                        c1 = pr.coeffs()[0]
                        val = sp.expand(-(r - c1 * t) / c1)
                        residuals[i] = 0
                        apply({t: val}); changed = True
                        break
                if changed: break
            residuals[:] = [r for r in residuals if r != 0]
        print(f'step {k}: unknowns {len(unk)} eqs {len(eqs)} rank {rank} new free {len(free)} '
              f'residuals {len(residuals)} symbols {sorted(set().union(*[r.free_symbols for r in residuals]) if residuals else [], key=str)} '
              f'{time.time()-t0:.1f}s', flush=True)
    return dict(W=W, A=A, B=Bm, C=C, U=U, P=Pp, residuals=residuals, subs=subs_all, alpha=alpha, beta=beta)

if __name__ == '__main__':
    out = main()
    print('residual count', len(out['residuals']))
    for r in out['residuals'][:6]:
        print('  ', sp.factor(r) if len(str(r)) < 400 else str(r)[:400])
