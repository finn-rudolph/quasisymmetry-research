"""M186 check 6: independent reimplementation of the nine-column polynomial of line.md.

No import from X155/M181.  Starting point: only the first-level rows with sources, which
checks/rows_direct.py verifies against the Euclidean strain equations,
    P y = alpha y + beta d + A chi u + Q sigma,      P d = e,
    P u = B0 D y + p.Y - omega sigma,                 P h = (p'/b) sigma,   P sigma = -C D sigma,
    X y = c e + delta h + j.Y,   X d = f D u + j*.Y + f sigma/2,   X u = s0,
and the bracket [X,P] = l k P + m D.  Everything else (P e, X e, P s0, P Xsigma, P X^2sigma, the
constraint X(Pe) - P(Xe) - l k Pe - m D e) is generated mechanically.  As in line.md the terms
H Xh and A H Xs (the w column) are dropped from the constraint; s0 = s + c B0 D d.

Reference: psi = phi0 rho^2/2 + Z (functions of rho only), A, p', gamma constant, C = gamma |B_*|^2/b.
Exact rational power series in rho - rho0.  Output: degrees of the six- and nine-column determinants
and the ratio of the top coefficient to  2 a16 (Q/c)^3 C^18 W_c.
"""
import sys
from fractions import Fraction as Fr
NS = 26   # series length

class S:
    __slots__ = ('c',)
    def __init__(self, c):
        c = list(c)[:NS]; self.c = c + [Fr(0)]*(NS - len(c))
    @staticmethod
    def const(a): return S([Fr(a)])
    def __add__(self, o):
        o = o if isinstance(o, S) else S.const(o); return S([a + b for a, b in zip(self.c, o.c)])
    __radd__ = __add__
    def __neg__(self): return S([-a for a in self.c])
    def __sub__(self, o): return self + (-(o if isinstance(o, S) else S.const(o)))
    def __rsub__(self, o): return S.const(o) - self
    def __mul__(self, o):
        if not isinstance(o, S): o = Fr(o); return S([a*o for a in self.c])
        r = [Fr(0)]*NS
        for i, a in enumerate(self.c):
            if a:
                for j_ in range(NS - i):
                    b = o.c[j_]
                    if b: r[i + j_] += a*b
        return S(r)
    __rmul__ = __mul__
    def inv(self):
        r = [Fr(0)]*NS; r[0] = 1/self.c[0]
        for n in range(1, NS):
            r[n] = -sum(self.c[k_]*r[n - k_] for k_ in range(1, n + 1))*r[0]
        return S(r)
    def __truediv__(self, o):
        return self*(o.inv() if isinstance(o, S) else Fr(1)/Fr(o))
    def __rtruediv__(self, o): return self.inv()*o
    def sqrt(self, root):
        root = Fr(root); assert root*root == self.c[0]
        r = [Fr(0)]*NS; r[0] = root
        for n in range(1, NS):
            r[n] = (self.c[n] - sum(r[k_]*r[n - k_] for k_ in range(1, n)))/(2*root)
        return S(r)
    def d(self): return S([self.c[i + 1]*(i + 1) for i in range(NS - 1)])
    def iszero(self): return not any(self.c[:NS - 12])   # top orders are lost to truncated derivatives

def run(rho0, G0, phi0, A0, p1, gamma, label):
    rho = S([Fr(rho0), 1])
    phi = rho*Fr(phi0)                 # psi_rho, psi_Z = 1
    G = (phi*phi + 1).sqrt(G0)
    T = lambda F: F.d()/G
    N = lambda F: phi*F.d()/G
    X = lambda F: phi*F.d()/(G*G)
    b = G/rho; ell = G.inv()
    Tr, Tz = G.inv(), -phi/G; Nr, Nz = phi/G, G.inv()
    k = T(Tr)*Nr + T(Tz)*Nz; q = N(Tr)*Nr + N(Tz)*Nz
    t = (rho*G).inv(); z = phi/(rho*G); g = T(b)/b
    assert (g + q + t).iszero() and (T(ell) - q*ell).iszero()
    A = S.const(A0); L = A/b; om = L/(rho*rho); eta = L*om
    c = -ell; f = c*(eta + 1); delta = c*rho; B0 = -(rho*rho).inv()
    alpha = -eta*t; beta = k - eta*z; chi = (eta*t - g)/b; Q = -(eta + 1)*Fr(1, 2)
    m = X(om) - ell*k*om
    Bsq = b*b*(eta + 1); C = Bsq/b*Fr(gamma)
    Jc = X(om + C) - ell*k*(om + C)
    pb = S.const(p1)/b
    # linear forms: {field: {deg: S}}
    def add(F, H, s=1):
        R = {fl: dict(v) for fl, v in F.items()}
        for fl, v in H.items():
            tgt = R.setdefault(fl, {})
            for dg, cf in v.items():
                tgt[dg] = tgt[dg] + cf*s if dg in tgt else cf*s
        return R
    def mul(F, cf, shift=0):
        return {fl: {dg + shift: v*cf for dg, v in pl.items()} for fl, pl in F.items()}
    def fld(name, cf=None, deg=0):
        return {name: {deg: (cf if cf is not None else S.const(1))}}
    def lin(*terms):
        R = {}
        for name, cf, dg in terms: R = add(R, fld(name, cf, dg))
        return R
    PR, XR = {}, {}
    def apply(F, rule, dcoef):
        R = {}
        for fl, pl in F.items():
            for dg, cf in pl.items():
                R = add(R, fld(fl, dcoef(cf), dg))
                R = add(R, mul(rule[fl], cf, dg))
        return R
    Pf = lambda F: apply(F, PR, T)
    Xf = lambda F: apply(F, XR, X)
    Yrow = lambda row: lin(('y', row[0], 0), ('d', row[1], 0), ('u', row[2], 0))
    p_row = (-om*t*2, -om*z*2, eta*t*2)
    j_row = (-ell*k, ell*q, X(L) + ell*k*L)
    js_row = (-ell*(q + t + eta*t), -ell*(eta + 1)*z, ell*(q + t + eta*t)*L)
    PR['y'] = lin(('y', alpha, 0), ('d', beta, 0), ('u', A*chi, 0), ('S', Q, 0))
    PR['d'] = fld('e')
    PR['u'] = add(add(fld('y', B0, 1), Yrow(p_row)), fld('S', -om))
    PR['h'] = fld('S', pb)
    PR['S'] = fld('S', -C, 1)
    XR['y'] = add(lin(('e', c, 0), ('h', delta, 0)), Yrow(j_row))
    XR['d'] = add(add(fld('u', f, 1), Yrow(js_row)), fld('S', f*Fr(1, 2)))
    XR['u'] = fld('s0')
    XR['S'] = fld('U'); XR['U'] = fld('V')
    lk = ell*k
    def comm(Fx_of_P, Pform, field):      # X(P field) - l k P field - m D field  = P(X field)
        return add(add(Fx_of_P, mul(Pform, lk), -1), fld(field, m, 1), -1)
    # P e from P(X y) = X(P y) - l k P y - m D y, X y = c e + delta h + j.Y
    PXy = comm(Xf(PR['y']), PR['y'], 'y')
    rest = add(lin(('h', delta, 0)), Yrow(j_row))
    PR_partial = dict(PR)
    Prest = apply(rest, PR_partial, T)
    num = add(add(PXy, Prest, -1), fld('e', T(c)), -1)
    PR['e'] = mul(num, c.inv())
    # X e = P(X d) + l k e + m D d
    XR['e'] = add(add(Pf(XR['d']), fld('e', lk)), fld('d', m, 1))
    # P s0 = X(P u) - l k P u - m D u
    PR['s0'] = comm(Xf(PR['u']), PR['u'], 'u')
    PR['U'] = comm(Xf(PR['S']), PR['S'], 'S')
    PR['V'] = comm(Xf(PR['U']), PR['U'], 'U')
    # check (6) of line.md
    exp_U = lin(('U', -C, 1), ('S', -Jc, 1))
    exp_V = lin(('V', -C, 1), ('U', -Jc*2, 1), ('S', -(X(Jc) - lk*Jc), 1))
    def same(F, H):
        Dd = add(F, H, -1)
        return all(cf.iszero() for pl in Dd.values() for cf in pl.values())
    assert same(PR['U'], exp_U) and same(PR['V'], exp_V)
    # dropped: X h -> 0 and X s -> 0 with s0 = s + c B0 D d
    XR['h'] = {}
    XR['s0'] = Xf(fld('d', c*B0, 1))
    cons = add(add(add(Xf(PR['e']), Pf(XR['e']), -1), mul(PR['e'], lk), -1), fld('e', m, 1), -1)
    # top V part of the constraint
    gc = c*c*((rho*rho).inv() + (om + C)*(om + C))
    top = {('V', 0): Q/c, ('S', 2): Q/c*gc}
    chk = all((cons[fl][dg] - v).c[0] == 0 for (fl, dg), v in top.items())
    degs = {fl: max(dg for dg, cf in cons.get(fl, {0: S.const(0)}).items() if not cf.iszero()) if any(not cf.iszero() for cf in cons.get(fl, {}).values()) else '-' for fl in ('y', 'd', 'u', 'e', 's0', 'h', 'S', 'U', 'V')}
    fields = ['y', 'd', 'u', 'e', 's0', 'h', 'S', 'U', 'V']
    rows = [cons]
    for _ in range(8): rows.append(Pf(rows[-1]))
    def entry(F, fl):
        pl = F.get(fl, {})
        return {dg: cf.c[0] for dg, cf in pl.items() if cf.c[0] != 0}
    mat = [[entry(F, fl) for fl in fields] for F in rows]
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
                    fct = a[r][i]/a[i][i]
                    a[r] = [x1 - fct*x2 for x1, x2 in zip(a[r], a[i])]
        return det
    def interp(M, n, npts):
        xs = list(range(1, npts + 1)); ys = [det_at(M, n, x) for x in xs]
        # Newton divided differences -> monomial coefficients
        coef = ys[:]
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
    p6 = interp([r[:6] for r in mat[:6]], 6, 40)
    p9 = interp(mat, 9, 70)
    Wc = Jc*T(T(gc)) - T(Jc)*T(gc) + Jc*Jc*Jc*2
    QC = Q/c
    C18 = S.const(1)
    for _ in range(18): C18 = C18*C
    pred = (QC*QC*QC*C18*Wc).c[0]*2*p6[-1]
    # Lemma 6 / X155 (17)-(18).  Here the w column is dropped before iterating, so the fast row is the
    # unsimplified row of X155 section 3 without its H A (...) term (the feedback of the w row).  Checked:
    # (i) unsimplified row with that term == simplified (18) as series; (ii) a16 == +- J * (J I') * det(L M_f^i)_{i=1..4}
    Jx = beta*f/c; Ip = c*rho*B0; Shat = (q - t) + eta*q/(eta + 1); Hh = chi/c
    p_u = eta*t*2; p_d = -om*z*2; j_u = X(L) + ell*k*L
    C_d = c*B0*(p_u - (q - t)*2); V_u = B0*j_u + p_d*f - m
    C_Y = -T(f*B0) - (T(f) + f*p_u)*B0; C_E = -m*4 - V_u
    full_d = Jx*C_d + Hh*A*V_u*c*B0 + C_Y*beta + C_E*A*chi*B0
    full_u = Jx*V_u + Hh*A*C_d*f + C_Y*A*chi + C_E*Jx
    Ld18 = (f*B0*Shat*beta + m*A*chi*B0)*(-4); Lu18 = (f*B0*Shat*A*chi + m*Jx)*(-4)
    eq18 = (full_d - Ld18).iszero() and (full_u - Lu18).iszero()
    red_d = full_d - Hh*A*V_u*c*B0; red_u = full_u - Hh*A*C_d*f
    v0 = lambda ser: ser.c[0]
    Mf = [[0, v0(beta), v0(A*chi), 0], [0, 0, 0, 1], [v0(B0), 0, 0, 0], [0, v0(A*chi*B0), v0(Jx), 0]]   # rows: images of y,d,u,e
    def krylov(Ld, Lu):
        row = [Fr(0), v0(Ld), v0(Lu), Fr(0)]; kr = []
        for _ in range(4):
            row = [sum(row[i]*Mf[i][j_] for i in range(4)) for j_ in range(4)]
            kr.append(row)
        return det_at([[{0: x_} for x_ in r_] for r_ in kr], 4, 1)
    lemma6 = v0(Jx)*v0(Jx)*v0(Ip)*krylov(red_d, red_u)
    lem_line = "   X155 unsimplified fast row == (18): %s | a16(reduced) / [J^2 I' det(L_red M_f^i)_{i=1..4}] = %s | H at the point = %s" % (
        eq18, p6[-1]/lemma6 if lemma6 != 0 else None, v0(Hh))
    lines = ["%s: rho0=%s, psi=%s rho^2/2+Z, A=%s, p'=%s, gamma=%s" % (label, rho0, phi0, A0, p1, gamma),
             "   constraint degrees in D on (y,d,u,e,s0,h,sigma,Xsigma,X^2sigma): %s" % [degs[f_] for f_ in fields],
             "   constraint top V part (Q/c) X^2sigma + (Q/c) g_c D^2 sigma: %s; (6) reproduced: True" % chk,
             "   degree six-column %d, degree nine-column %d" % (len(p6) - 1, len(p9) - 1),
             "   a37 / [2 a16 (Q/c)^3 C^18 W_c] = %s" % (p9[37]/pred if len(p9) > 37 and pred != 0 else None), lem_line]
    return lines
if __name__ == '__main__':
    out = []
    for args in [(Fr(3, 4), Fr(5, 4), 1, 1, 0, 1, "referee's sample"),
                 (Fr(3, 8), Fr(5, 4), 2, Fr(2, 3), Fr(1, 2), Fr(-3, 5), "second sample"),
                 (Fr(5, 12), Fr(13, 12), 1, Fr(-7, 4), Fr(-1, 3), Fr(5, 2), "third sample")]:
        ls = run(*args)
        for x in ls: print(x, flush=True)
        out += ls
    open(__file__.replace('.py', '.txt'), 'w').write("\n".join(out) + "\n")
