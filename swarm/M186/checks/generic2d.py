"""M186 check 8: the eight-column (X155) and nine-column (line.md) polynomials on a GENERIC reference.

Why: the samples psi = phi0 rho^2/2 + Z of nine.py / nine_indep.py are invariant under Z-translation, and on such
references the eight-column determinant and the exact slow factor vanish identically (eight_indep.txt).  Here psi is a
random cubic in (rho - rho0, Z - Z0) with grad psi = (3,4) at the base point, A, p', gamma polynomial in psi.

Own derivation, nothing imported from X155/M181: first-level rows (verified against the strain equations in rows_direct.py)
+ the bracket [X,P] = l k P + m D.  Arithmetic: truncated 2D power series modulo a prime (exact rational identities
are tested modulo two primes below 2^31, so 'ratio = 1' means equality mod p; this is evidence at CLAIM level per prime).

usage: generic2d.py <prime index 0|1>
"""
import sys, random, time
import numpy as np
PRIMES = [2147483647, 2147483629]
P = PRIMES[int(sys.argv[1]) if len(sys.argv) > 1 else 0]
NT = 17; n = NT + 1
MASK = np.fromfunction(lambda i, j: (i + j <= NT), (n, n)).astype(np.int64)
inv_ = lambda a: pow(int(a) % P, P - 2, P)
fr = lambda a, b=1: (int(a) % P)*inv_(b) % P

class S:
    __slots__ = ('a',)
    def __init__(self, a): self.a = a
    @staticmethod
    def const(c):
        a = np.zeros((n, n), dtype=np.int64); a[0, 0] = int(c) % P; return S(a)
    def __add__(s, o):
        o = o if isinstance(o, S) else S.const(o); return S((s.a + o.a) % P)
    __radd__ = __add__
    def __neg__(s): return S((-s.a) % P)
    def __sub__(s, o): return s + (-(o if isinstance(o, S) else S.const(o)))
    def __rsub__(s, o): return S.const(o) - s
    def __mul__(s, o):
        if not isinstance(o, S): return S(s.a*(int(o) % P) % P)
        a, b = s.a, o.a
        r = np.zeros((n, n), dtype=np.int64)
        nz = np.argwhere(a)
        for i, j in nz:
            r[i:, j:] = (r[i:, j:] + int(a[i, j])*b[:n - i, :n - j]) % P
        return S(r*MASK)
    __rmul__ = __mul__
    def inv(s):
        r = S.const(inv_(s.a[0, 0])); two = S.const(2)
        for _ in range(6): r = r*(two - s*r)
        return r
    def __truediv__(s, o): return s*(o.inv() if isinstance(o, S) else inv_(o))
    def sqrt(s, root):
        assert (root*root - int(s.a[0, 0])) % P == 0
        r = S.const(root); half = inv_(2)
        for _ in range(6): r = (r + s/r)*half
        return r
    def dr(s):
        a = np.zeros((n, n), dtype=np.int64); a[:-1, :] = s.a[1:, :]*np.arange(1, n)[:, None] % P; return S(a)
    def dz(s):
        a = np.zeros((n, n), dtype=np.int64); a[:, :-1] = s.a[:, 1:]*np.arange(1, n)[None, :] % P; return S(a)
    def c0(s): return int(s.a[0, 0])
    def iszero(s, lose=13):
        return not (s.a*np.fromfunction(lambda i, j: (i + j <= NT - lose), (n, n)).astype(np.int64)).any()

def geometry(seed):
    rnd = random.Random(seed)
    rho0 = fr(7, 5)
    x = np.zeros((n, n), dtype=np.int64); x[1, 0] = 1; x = S(x)       # rho - rho0
    y = np.zeros((n, n), dtype=np.int64); y[0, 1] = 1; y = S(y)       # Z - Z0
    rho = x + rho0
    psi = x*3 + y*4
    mon = {(2, 0): x*x, (1, 1): x*y, (0, 2): y*y, (3, 0): x*x*x, (2, 1): x*x*y, (1, 2): x*y*y, (0, 3): y*y*y}
    for key, mm in mon.items(): psi = psi + mm*fr(rnd.randint(-7, 7), rnd.randint(2, 5))
    pr, pz = psi.dr(), psi.dz()
    G = (pr*pr + pz*pz).sqrt(5)
    g = dict(rho=rho, psi=psi, G=G)
    g['T'] = lambda F: (pz*F.dr() - pr*F.dz())/G
    g['N'] = lambda F: (pr*F.dr() + pz*F.dz())/G
    g['Tv'] = (pz/G, -pr/G); g['Nv'] = (pr/G, pz/G)
    g['A'] = psi*fr(rnd.randint(1, 5), 3) + psi*psi*fr(rnd.randint(-3, 3), 2) + fr(5, 4)
    g['pp'] = psi*fr(rnd.randint(-4, 4), 3) + fr(1, 2)
    g['gam'] = psi*fr(rnd.randint(1, 4), 5) + fr(-3, 5)
    return g

def build(g, sources):
    rho, G, A = g['rho'], g['G'], g['A']; T, N = g['T'], g['N']
    ell = G.inv(); X = lambda F: ell*N(F)
    b = G/rho; Tv, Nv = g['Tv'], g['Nv']
    k = T(Tv[0])*Nv[0] + T(Tv[1])*Nv[1]; q = N(Tv[0])*Nv[0] + N(Tv[1])*Nv[1]
    t = T(rho)/rho; z = N(rho)/rho; gg = T(b)/b
    assert (gg + q + t).iszero() and (T(ell) - q*ell).iszero()
    L = A/b; om = L/(rho*rho); eta = L*om
    c = -ell; f = c*(eta + 1); delta = c*rho; B0 = -(rho*rho).inv()
    alpha = -eta*t; beta = k - eta*z; chi = (eta*t - gg)/b; Q = -(eta + 1)*inv_(2)
    m = X(om) - ell*k*om; lk = ell*k
    C = b*(eta + 1)*g['gam']; Jc = X(om + C) - lk*(om + C); pb = g['pp']/b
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
    if sources:
        PR['y'] = add(PR['y'], fld('S', Q)); PR['u'] = add(PR['u'], fld('S', -om)); PR['h'] = fld('S', pb)
        PR['S'] = fld('S', -C, 1); XR['d'] = add(XR['d'], fld('S', f*inv_(2)))
        XR['S'] = fld('U'); XR['U'] = fld('V')
    comm = lambda XofP, Pform, field: add(add(XofP, mul(Pform, lk), -1), fld(field, m, 1), -1)
    PXy = comm(Xf(PR['y']), PR['y'], 'y')
    rest = add(lin(('h', delta, 0)), Yrow(j_row))
    PR['e'] = mul(add(add(PXy, apply(rest, PR, T), -1), fld('e', T(c)), -1), c.inv())
    XR['e'] = add(add(Pf(XR['d']), fld('e', lk)), fld('d', m, 1))
    PR['s0'] = comm(Xf(PR['u']), PR['u'], 'u')
    if sources:
        PR['U'] = comm(Xf(PR['S']), PR['S'], 'S'); PR['V'] = comm(Xf(PR['U']), PR['U'], 'U')
        XR['h'] = {}; XR['s0'] = Xf(fld('d', c*B0, 1))          # w column dropped: X h -> 0, X s -> 0
        fields = ['y', 'd', 'u', 'e', 's0', 'h', 'S', 'U', 'V']
    else:
        XR['h'] = fld('Xh'); XR['s0'] = fld('Xs0')
        PR['Xh'] = comm(Xf(PR['h']), PR['h'], 'h'); PR['Xs0'] = comm(Xf(PR['s0']), PR['s0'], 's0')
        fields = ['y', 'd', 'u', 'e', 's0', 'h', 'Xs0', 'Xh']
    cons = add(add(add(Xf(PR['e']), Pf(XR['e']), -1), mul(PR['e'], lk), -1), fld('e', m, 1), -1)
    rows = [cons]
    for _ in range(len(fields) - 1): rows.append(Pf(rows[-1]))
    mat = [[{dg: cf.c0() for dg, cf in F.get(fl, {}).items() if cf.c0()} for fl in fields] for F in rows]
    loc = dict(locals())
    return mat, loc

def det_at(M, nn, x):
    a = [[sum(cf*pow(x, dg, P) for dg, cf in M[i][j].items()) % P for j in range(nn)] for i in range(nn)]
    det = 1
    for i in range(nn):
        piv = next((r for r in range(i, nn) if a[r][i]), None)
        if piv is None: return 0
        if piv != i: a[i], a[piv] = a[piv], a[i]; det = -det
        det = det*a[i][i] % P; iv = inv_(a[i][i])
        for r in range(i + 1, nn):
            if a[r][i]:
                fct = a[r][i]*iv % P; a[r] = [(x1 - fct*x2) % P for x1, x2 in zip(a[r], a[i])]
    return det % P
def interp(M, nn, npts):
    xs = list(range(1, npts + 1)); coef = [det_at(M, nn, x) for x in xs]
    for j in range(1, npts):
        for i in range(npts - 1, j - 1, -1):
            coef[i] = (coef[i] - coef[i - 1])*inv_(xs[i] - xs[i - j]) % P
    poly = [0]
    for i in range(npts - 1, -1, -1):
        new = [0]*(len(poly) + 1)
        for d_, cf in enumerate(poly):
            new[d_ + 1] = (new[d_ + 1] + cf) % P; new[d_] = (new[d_] - cf*xs[i]) % P
        new[0] = (new[0] + coef[i]) % P; poly = new
    while len(poly) > 1 and poly[-1] == 0: poly.pop()
    return poly
def krylov(L_d, L_u, v):
    Mf = [[0, v['beta'].c0(), (v['A']*v['chi']).c0(), 0], [0, 0, 0, 1], [v['B0'].c0(), 0, 0, 0],
          [0, (v['A']*v['chi']*v['B0']).c0(), v['Jx'].c0(), 0]]
    row = [0, L_d.c0(), L_u.c0(), 0]; kr = []
    for _ in range(4):
        row = [sum(row[i]*Mf[i][j] for i in range(4)) % P for j in range(4)]; kr.append(row)
    return det_at([[{0: x_} for x_ in r_] for r_ in kr], 4, 1)
def common(v):
    v['Jx'] = v['beta']*v['f']/v['c']; v['Ip'] = v['c']*v['rho']*v['B0']; v['Hh'] = v['chi']/v['c']
    q, t, eta, m, c, B0, f, om, z, A, chi, beta, Jx, Hh = (v[k_] for k_ in 'q t eta m c B0 f om z A chi beta Jx Hh'.split())
    v['Shat'] = (q - t) + eta*q/(eta + 1); v['p_u'] = eta*t*2
    v['C_d'] = c*B0*(v['p_u'] - (q - t)*2); v['V_u'] = B0*(v['X'](v['L']) + v['ell']*v['k']*v['L']) + (-om*z*2)*f - m
    v['L18'] = ((f*B0*v['Shat']*beta + m*A*chi*B0)*(-4), (f*B0*v['Shat']*A*chi + m*Jx)*(-4))
    v['Lred'] = (v['L18'][0] - Hh*A*v['V_u']*c*B0, v['L18'][1] - Hh*A*v['C_d']*f)
    return v
if __name__ == '__main__':
    out = []
    def say(*a):
        s = " ".join(str(x) for x in a); print(s, flush=True); out.append(s)
    say("prime", P, "| truncation order", NT)
    for seed in (1, 2):
        t0 = time.time(); g = geometry(seed)
        # ---- nine columns with sources
        mat, v = build(g, True); v = common(v)
        p6 = interp([r[:6] for r in mat[:6]], 6, 40); p9 = interp(mat, 9, 75)
        T = v['T']; gc = v['c']*v['c']*((v['rho']*v['rho']).inv() + (v['om'] + v['C'])*(v['om'] + v['C']))
        Jc = v['Jc']; Wc = Jc*T(T(gc)) - T(Jc)*T(gc) + Jc*Jc*Jc*2
        QC = v['Q']/v['c']; C18 = S.const(1)
        for _ in range(18): C18 = C18*v['C']
        pred9 = (QC*QC*QC*C18*Wc).c0()*2*p6[-1] % P
        a16red = v['Jx'].c0()**2*v['Ip'].c0()*krylov(v['Lred'][0], v['Lred'][1], v) % P
        ok6 = all((v['PR']['U'][fl][1] + cf).iszero() for fl, cf in (('U', v['C']), ('S', Jc)))
        say("seed %d nine columns: degree six-column %d, degree nine-column %d | a37/[2 a16 (Q/c)^3 C^18 W_c] = %s | a16/[J^2 I' det(L_red M_f^i)] = %s | (6) ok: %s | %.0f s"
            % (seed, len(p6) - 1, len(p9) - 1, p9[37]*inv_(pred9) % P if len(p9) > 37 else None, p6[-1]*inv_(a16red) % P, ok6, time.time() - t0))
        # ---- row structure used by the (P/N)^r argument of line.md (J_c == 0 case) and by M186's three-point variant
        Cc, QCc, gcc = v['C'].c0(), QC.c0(), gc.c0()
        ok_V = True
        for i, r_ in enumerate(mat):
            sg, xs, xxs = r_[6], r_[7], r_[8]
            ok_V = ok_V and max(sg, default=0) <= i + 2 and max(xs, default=0) <= i and max(xxs, default=0) <= i
            ok_V = ok_V and (sg.get(i + 2, 0) - pow(P - Cc, i, P)*QCc*gcc) % P == 0 and (xxs.get(i, 0) - pow(P - Cc, i, P)*QCc) % P == 0
        wtU = [0, 1, 1, 2, 3, 1]; ordU = [5, 5, 6, 7, 8, 9, 10, 11, 12]
        ok_U = True
        for i, r_ in enumerate(mat):
            cols = [dict(x_) for x_ in r_[:6]]
            for dg, x_ in r_[4].items():
                cols[1][dg + 1] = (cols[1].get(dg + 1, 0) + (v['c']*v['B0']).c0()*x_) % P
            ok_U = ok_U and all(max([2*dg + wtU[j_] for dg, x_ in cols[j_].items() if x_ % P], default=-99) <= ordU[i] for j_ in range(6))
        say("seed %d nine columns, rows i = 0..8: sigma entry has degree <= i+2 with top (-C)^i (Q/c) g_c, X^2sigma entry degree <= i with top (-C)^i (Q/c), Xsigma entry degree <= i: %s | U block orders <= (5,5,6,...,12): %s"
            % (seed, ok_V, ok_U))
        # ---- eight columns, common line
        t0 = time.time(); mat, v = build(g, False); v = common(v)
        p8 = interp(mat, 8, 50)
        A, Ip, Jx, Hh, beta, chi, B0, c, f, m = (v[k_] for k_ in 'A Ip Jx Hh beta chi B0 c f m'.split())
        dot = lambda F: v['T'](F)/Ip
        Delta = beta*Jx - A*A*chi*chi*B0; dst = A*A*chi*Hh/Delta; ust = -A*beta*Hh/Delta
        b_s = A*(v['V_u']*c*B0*dst + v['C_d']*f*ust + v['V_u'] - m)
        mu = A*m/Ip; pst = v['p_u']/Ip; bst = b_s/Ip; fs = Hh/Jx
        Gs = dot(fs) + mu*fs*fs; aa = pst + fs*(mu - bst)
        dd = dot(Gs)*dot(Gs)*3 - Gs*dot(dot(Gs))*2 + fs*mu*Gs*dot(Gs)*4 - (dot(aa)*2 + aa*aa - fs*mu*aa*4)*Gs*Gs - mu*Gs*Gs*Gs*4
        a16 = Jx.c0()**2*Ip.c0()*krylov(v['L18'][0], v['L18'][1], v) % P
        pred8 = a16*pow((-B0*Delta).c0(), 2, P)*Jx.c0()**2*pow(Ip.c0(), 5, P)*dd.c0() % P
        a21 = p8[21]*inv_(A.c0()**2) % P if len(p8) > 21 else None
        ratio = a21*inv_(pred8) % P if a21 is not None and pred8 else None
        # ---- row orders in lambda (D = lambda^2) in the coordinates (y,d,u,e,s,h | w,r) of X155 (17)
        # s0 = s + c B0 D d,  X s0 = X s + X(c B0 D d),  w = X h + A X s,  r = A X h
        FX = v['Xf']({'d': {1: c*B0}})
        padd = lambda p_, q_, sh=0, cf=1: {**p_, **{dg + sh: (p_.get(dg + sh, 0) + cf*x_) % P for dg, x_ in q_.items()}}
        new = []
        for r_ in mat:
            colw = {dg: x_*inv_(A.c0()) % P for dg, x_ in r_[6].items()}
            cols = [dict(x_) for x_ in r_[:6]]
            cols[1] = padd(cols[1], r_[4], 1, (c*B0).c0())
            for j_, fl in enumerate(['y', 'd', 'u', 'e', 's0', 'h']):
                for dg, cf in FX.get(fl, {}).items():
                    cols[j_] = padd(cols[j_], r_[6], dg, cf.c0())
            colr = {dg: x_ for dg, x_ in padd(r_[7], colw, 0, P - 1).items()}
            colr = {dg: x_*inv_(A.c0()) % P for dg, x_ in colr.items()}
            new.append(cols + [colw, colr])
        wts = [0, 1, 1, 2, 3, 1, 5, 3]; ords = [5, 5, 6, 7, 8, 9, 10, 11]
        order = lambda p_, w_: max([2*dg + w_ for dg, x_ in p_.items() if x_ % P], default=-99)
        ok_ord = all(order(new[i][j_], wts[j_]) <= ords[i] for i in range(8) for j_ in range(8))
        top0 = [new[0][j_].get((5 - wts[j_])//2, 0) % P if (5 - wts[j_]) % 2 == 0 else 0 for j_ in range(8)]
        ok_top0 = top0 == [0, 0, 0, 0, Jx.c0(), 0, Hh.c0(), 0]
        ok_h1 = new[1][5].get(2, 0) % P == (Jx*Ip).c0()
        det_new = interp(new, 8, 50)
        say("seed %d eight columns, X155 coordinates: row orders <= (5,5,6,...,11) with weights (0,1,1,2,3,1,5,3): %s | order-5 part of row 0 = J s + H w: %s | row 1, h entry at order 5 = J I': %s | det equals A^-2 det(mine): %s"
            % (seed, ok_ord, ok_top0, ok_h1, len(det_new) == len(p8) and all((x_*A.c0()**2 - y_) % P == 0 or (x_*A.c0()**2 + y_) % P == 0 for x_, y_ in zip(det_new, p8))))
        # ---- M186 simplification of return.md, Case 1: with h = r = 0 the six columns (y,d,u,e,s,w) of rows 0..5
        dot0 = lambda F: v['T'](F)/Ip
        fs0 = Hh/Jx; Gcal = dot0(fs0) + (A*m/Ip)*fs0*fs0            # G = (T F_* + A m F_*^2)/I'
        sub = [[r_[j_] for j_ in (0, 1, 2, 3, 4, 6)] for r_ in new[:6]]
        psw = interp(sub, 6, 40)
        a16f = Jx.c0()**2*Ip.c0()*krylov(v['L18'][0], v['L18'][1], v) % P
        rat = psw[14]*inv_(a16f*Gcal.c0()) % P if len(psw) > 14 and Gcal.c0() else None
        say("seed %d six columns (y,d,u,e,s,w), rows 0..5: degree %d | a14/[a16 G], a16 = J^2 I' det(L_f M_f^i), G = (T F_* + A m F_*^2)/I': %s (%s)"
            % (seed, len(psw) - 1, rat, {1: '+1', P - 1: '-1'}.get(rat, 'neither')))
        # ---- transport rows in X155 coordinates (y,d,u,e,s,h,w,r): s0 = s + c B0 D d, X s0 = (w - X h)/A + F_X, X h = r/A
        add_, mul_, fld_, Pf_ = v['add'], v['mul'], v['fld'], v['Pf']
        Ainv = A.inv()
        def to155(F):
            R = {}
            for fl, pl in F.items():
                for dg, cf in pl.items():
                    if fl == 's0': sub = add_(fld_('s'), fld_('d', c*B0, 1))
                    elif fl == 'Xs0': sub = add_(add_(fld_('w', Ainv), fld_('r', Ainv*Ainv), -1), to155(FX))
                    elif fl == 'Xh': sub = fld_('r', Ainv)
                    else: sub = fld_(fl)
                    R = add_(R, mul_(sub, cf, dg))
            return R
        assert v['T'](A).iszero()
        rows155 = {fl: to155(v['PR'][fl]) for fl in ('y', 'd', 'u', 'e', 'h')}
        rows155['s'] = to155(add_(v['PR']['s0'], Pf_(fld_('d', c*B0, 1)), -1))
        rows155['w'] = to155(add_(add_(mul_(v['PR']['Xs0'], A), mul_(Pf_(FX), A), -1), v['PR']['Xh']))
        rows155['r'] = to155(mul_(v['PR']['Xh'], A))
        wt = dict(y=0, d=1, u=1, e=2, s=3, h=1, w=5, r=3)
        def roword(F):
            return max([2*dg + wt[fl] for fl, pl in F.items() for dg, cf in pl.items() if cf.c0()], default=-99)
        ords_tr = {fl: roword(rows155[fl]) - wt[fl] for fl in wt}
        ok_tr = all(ords_tr[fl] <= (0 if fl in 'swhr' else 1) for fl in wt)
        closed6 = all(set(fl for fl, pl in rows155[f_].items() if any(cf.c0() for cf in pl.values())) <= set('yduesh') for f_ in 'yduesh')
        pw = rows155['w']
        pu_ok = (pw['w'][0] - v['p_u']).iszero() and all(not cf.c0() for dg, cf in pw['w'].items() if dg) \
            and (pw['r'][1] - Ip).iszero() and all(not cf.c0() for dg, cf in pw['r'].items() if dg != 1)
        say("seed %d transport rows in X155 coordinates: order minus weight = %s; <= 1, and <= 0 for s,w,h,r: %s | six fields closed: %s | P w = p_u w + D I' r + (six fields): %s"
            % (seed, ords_tr, ok_tr, closed6, pu_ok))
        say("seed %d eight columns: degree %d | a21/[a16 det(M_f)^2 J^2 I'^5 d] = %s (%s) | H = %s, d = %s (mod p) | %.0f s"
            % (seed, len(p8) - 1, ratio, {1: '+1', P - 1: '-1'}.get(ratio, 'neither'), Hh.c0(), dd.c0(), time.time() - t0))
    open(__file__.replace('.py', '_p%d.txt' % PRIMES.index(P)), 'w').write("\n".join(out) + "\n")
