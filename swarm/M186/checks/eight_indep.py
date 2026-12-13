"""M186 check 7: independent reimplementation of X155's eight-column polynomial (common line, no sources),
with the same starting point and series arithmetic as nine_indep.py (nothing imported from X155/M181).

Columns (y,d,u,e,s0,h,X s0,X h); w = X h + A X s, r = A X h, s0 = s + c B0 D d, so
det(mine) = A^2 det(columns ...,w,r).  Checks at rational samples (reference psi = phi0 rho^2/2 + Z):
  * degree 21;
  * the two columns: (C_i)_{Xh} - A^{-1}(C_i)_{Xs0} has no ... i.e. (C_i)_w = (T + p_u)^i H, (C_i)_r from the recursion
    (C_{i+1})_r = T (C_i)_r + D I' (C_i)_w, (C_0)_r = 0   (M181 infinite.md, 'Where w and r enter');
  * a21 = +- a16 det(M_f)^2 J^2 I'^5 d, with a16 = J^2 I' det(L_f M_f^i)_{i=1..4}, L_f = X155 (18), and the exact slow
    factor d of M181 review/continuation.md (used in return.md, Case 1).
"""
from fractions import Fraction as Fr
import nine_indep as ni
S = ni.S; NS = ni.NS

def run(rho0, G0, phi0, A0, label):
    rho = S([Fr(rho0), 1]); phi = rho*Fr(phi0)
    G = (phi*phi + 1).sqrt(G0)
    T = lambda F: F.d()/G
    N = lambda F: phi*F.d()/G
    X = lambda F: phi*F.d()/(G*G)
    b = G/rho; ell = G.inv()
    Tr, Tz = G.inv(), -phi/G; Nr, Nz = phi/G, G.inv()
    k = T(Tr)*Nr + T(Tz)*Nz; q = N(Tr)*Nr + N(Tz)*Nz
    t = (rho*G).inv(); z = phi/(rho*G); g = T(b)/b
    A = S.const(A0); L = A/b; om = L/(rho*rho); eta = L*om
    c = -ell; f = c*(eta + 1); delta = c*rho; B0 = -(rho*rho).inv()
    alpha = -eta*t; beta = k - eta*z; chi = (eta*t - g)/b
    m = X(om) - ell*k*om; lk = ell*k
    def add(F, H, s=1):
        R = {fl: dict(v) for fl, v in F.items()}
        for fl, v in H.items():
            tgt = R.setdefault(fl, {})
            for dg, cf in v.items():
                tgt[dg] = tgt[dg] + cf*s if dg in tgt else cf*s
        return R
    mul = lambda F, cf, shift=0: {fl: {dg + shift: v*cf for dg, v in pl.items()} for fl, pl in F.items()}
    fld = lambda name, cf=None, deg=0: {name: {deg: (cf if cf is not None else S.const(1))}}
    def lin(*terms):
        R = {}
        for name, cf, dg in terms: R = add(R, fld(name, cf, dg))
        return R
    PR, XR = {}, {}
    def apply(F, rule, dcoef):
        R = {}
        for fl, pl in F.items():
            for dg, cf in pl.items():
                R = add(R, fld(fl, dcoef(cf), dg)); R = add(R, mul(rule[fl], cf, dg))
        return R
    Pf = lambda F: apply(F, PR, T); Xf = lambda F: apply(F, XR, X)
    Yrow = lambda row: lin(('y', row[0], 0), ('d', row[1], 0), ('u', row[2], 0))
    p_row = (-om*t*2, -om*z*2, eta*t*2)
    j_row = (-ell*k, ell*q, X(L) + ell*k*L)
    js_row = (-ell*(q + t + eta*t), -ell*(eta + 1)*z, ell*(q + t + eta*t)*L)
    PR['y'] = lin(('y', alpha, 0), ('d', beta, 0), ('u', A*chi, 0))
    PR['d'] = fld('e'); PR['u'] = add(fld('y', B0, 1), Yrow(p_row)); PR['h'] = {}
    XR['y'] = add(lin(('e', c, 0), ('h', delta, 0)), Yrow(j_row))
    XR['d'] = add(fld('u', f, 1), Yrow(js_row)); XR['u'] = fld('s0')
    XR['h'] = fld('Xh'); XR['s0'] = fld('Xs0')
    comm = lambda XofP, Pform, field: add(add(XofP, mul(Pform, lk), -1), fld(field, m, 1), -1)
    PXy = comm(Xf(PR['y']), PR['y'], 'y')
    rest = add(lin(('h', delta, 0)), Yrow(j_row))
    num = add(add(PXy, apply(rest, PR, T), -1), fld('e', T(c)), -1)
    PR['e'] = mul(num, c.inv())
    XR['e'] = add(add(Pf(XR['d']), fld('e', lk)), fld('d', m, 1))
    PR['s0'] = comm(Xf(PR['u']), PR['u'], 'u')
    PR['Xh'] = comm(Xf(PR['h']), PR['h'], 'h')            # = -m D h
    PR['Xs0'] = comm(Xf(PR['s0']), PR['s0'], 's0')
    cons = add(add(add(Xf(PR['e']), Pf(XR['e']), -1), mul(PR['e'], lk), -1), fld('e', m, 1), -1)
    fields = ['y', 'd', 'u', 'e', 's0', 'h', 'Xs0', 'Xh']
    rows = [cons]
    for _ in range(7): rows.append(Pf(rows[-1]))
    entry = lambda F, fl: {dg: cf.c[0] for dg, cf in F.get(fl, {}).items() if cf.c[0] != 0}
    mat = [[entry(F, fl) for fl in fields] for F in rows]
    # interpolation helpers from nine_indep are local to run(); redo here
    def det_at(M, n, x):
        a = [[sum(cf*Fr(x)**dg for dg, cf in M[i][j_].items()) for j_ in range(n)] for i in range(n)]
        det = Fr(1)
        for i in range(n):
            piv = next((r for r in range(i, n) if a[r][i] != 0), None)
            if piv is None: return Fr(0)
            if piv != i: a[i], a[piv] = a[piv], a[i]; det = -det
            det *= a[i][i]
            for r in range(i + 1, n):
                if a[r][i] != 0:
                    fct = a[r][i]/a[i][i]; a[r] = [x1 - fct*x2 for x1, x2 in zip(a[r], a[i])]
        return det
    def interp(M, n, npts):
        xs = list(range(1, npts + 1)); coef = [det_at(M, n, x) for x in xs]
        for j_ in range(1, npts):
            for i in range(npts - 1, j_ - 1, -1):
                coef[i] = (coef[i] - coef[i - 1])/(xs[i] - xs[i - j_])
        poly = [Fr(0)]
        for i in range(npts - 1, -1, -1):
            new = [Fr(0)]*(len(poly) + 1)
            for d_, cf in enumerate(poly):
                new[d_ + 1] += cf; new[d_] -= cf*xs[i]
            new[0] += coef[i]; poly = new
        while len(poly) > 1 and poly[-1] == 0: poly.pop()
        return poly
    p8 = interp(mat, 8, 45)
    p6 = interp([r_[:6] for r_ in mat[:6]], 6, 40)     # full six-column block (with the feedback of the w row)
    # two columns
    Hh = chi/c; Ip = c*rho*B0; p_u = eta*t*2
    okw = True; okr = True
    colw = Hh; colr = S.const(0)
    zero = lambda ser: not any(ser.c[:NS - 14])
    for i, F in enumerate(rows):
        cs0 = F.get('Xs0', {}); ch = F.get('Xh', {})
        # mine: Xs0 column = A col_w ; Xh column = col_w + A col_r
        degs = set(cs0) | set(ch)
        for dg in degs:
            w_i = cs0.get(dg, S.const(0))/A
            r_i = (ch.get(dg, S.const(0)) - w_i)/A
            exp_w = colw if dg == 0 else S.const(0)
            exp_r = colr.get(dg, S.const(0)) if isinstance(colr, dict) else (colr if dg == 0 else S.const(0))
            okw = okw and zero(w_i - exp_w); okr = okr and zero(r_i - exp_r)
        # next predicted columns
        prev_r = colr if isinstance(colr, dict) else {0: colr}
        nxt = {dg: T(v) for dg, v in prev_r.items()}
        nxt[1] = nxt.get(1, S.const(0)) + Ip*colw
        colr = nxt; colw = T(colw) + p_u*colw
    # product formula
    v0 = lambda ser: ser.c[0]
    Jx = beta*f/c; Shat = (q - t) + eta*q/(eta + 1)
    p_d = -om*z*2; j_u = X(L) + ell*k*L
    C_d = c*B0*(p_u - (q - t)*2); V_u = B0*j_u + p_d*f - m
    Ld = (f*B0*Shat*beta + m*A*chi*B0)*(-4); Lu = (f*B0*Shat*A*chi + m*Jx)*(-4)
    Mf = [[0, v0(beta), v0(A*chi), 0], [0, 0, 0, 1], [v0(B0), 0, 0, 0], [0, v0(A*chi*B0), v0(Jx), 0]]
    row = [Fr(0), v0(Ld), v0(Lu), Fr(0)]; kr = []
    for _ in range(4):
        row = [sum(row[i]*Mf[i][j_] for i in range(4)) for j_ in range(4)]; kr.append(row)
    a16 = v0(Jx)**2*v0(Ip)*det_at([[{0: x_} for x_ in r_] for r_ in kr], 4, 1)
    Delta = beta*Jx - A*A*chi*chi*B0
    detMf = v0(-B0*Delta)
    dst = A*A*chi*Hh/Delta; ust = -A*beta*Hh/Delta
    b_s = A*(V_u*c*B0*dst + C_d*f*ust + V_u - m)
    dot = lambda F: T(F)/Ip
    mu = A*m/Ip; pst = p_u/Ip; bst = b_s/Ip; fs = Hh/Jx
    Gs = dot(fs) + mu*fs*fs; aa = pst + fs*(mu - bst)
    dd = dot(Gs)*dot(Gs)*3 - Gs*dot(dot(Gs))*2 + fs*mu*Gs*dot(Gs)*4 - (dot(aa)*2 + aa*aa - fs*mu*aa*4)*Gs*Gs - mu*Gs*Gs*Gs*4
    pred = a16*detMf**2*v0(Jx)**2*v0(Ip)**5*v0(dd)
    a21 = p8[21]/Fr(A0)**2 if len(p8) > 21 else None
    return ["%s: rho0=%s, psi=%s rho^2/2+Z, A=%s" % (label, rho0, phi0, A0),
            "   degree eight-column %d | degree six-column (full) %d | a16(full)/[J^2 I' det(L_f M_f^i), L_f=(18)] = %s"
            % (len(p8) - 1, len(p6) - 1, p6[-1]/a16),
            "   w column = (T+p_u)^i H: %s | r column recursion: %s" % (okw, okr),
            "   a21 / [a16 det(M_f)^2 J^2 I'^5 d] = %s | exact slow factor d at the point = %s, H = %s | det8 at D=2,3: %s"
            % (a21/pred if a21 is not None and pred != 0 else None, v0(dd), v0(Hh), [det_at(mat, 8, 2), det_at(mat, 8, 3)])]
if __name__ == '__main__':
    out = []
    for args in [(Fr(3, 4), Fr(5, 4), 1, 1, "sample 1"), (Fr(3, 8), Fr(5, 4), 2, Fr(2, 3), "sample 2"),
                 (Fr(5, 12), Fr(13, 12), 1, Fr(-7, 4), "sample 3")]:
        ls = run(*args)
        for x in ls: print(x, flush=True)
        out += ls
    open(__file__.replace('.py', '.txt'), 'w').write("\n".join(out) + "\n")
