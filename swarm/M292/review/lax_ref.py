"""Referee check (exact, sympy) of M292 Theorem 2, written from structure.md section 2 only.

Frame system in phi:  Psi_phi = Psi W,  W = -(i/2)(b sin(phi) s1 + a cos(phi) s2 + r s3).
In X = e^{i phi}:  d/dphi = i X d/dX, so Psi_X = Psi * W/(i X).
Claimed deformation:  Psi_t = Psi Bm(X), with
    Bm = rdot * [ (i/(4a) s1 - 1/(4b) s2) X + (i/(4a) s1 + 1/(4b) s2) / X ],
    adot = rdot (1/b - r/a),  bdot = rdot (1/a - r/b).
Zero curvature for Psi_X = Psi A, Psi_t = Psi Bm:  A_t - Bm_X + [A, Bm] = 0  (sign derived below).
Derivation of the sign: Psi_{Xt} = Psi_t A + Psi A_t = Psi (Bm A + A_t);  Psi_{tX} = Psi (A Bm + Bm_X).
Hence A_t + Bm A = Bm_X + A Bm, i.e.  A_t = Bm_X + [A, Bm].

Also checks: (1) the same identity directly in phi (no change of variable), W_t = Bm_phi + [W, Bm];
(2) the reduction of V to Painleve III; (3) the brief-variable form of V; (4) the (A, r, y) form used in
qs_vs_p3.py; (5) VE = a^2 + b^2 for E = r^2 + (a^2+b^2)/2 and D_s = 2(1-r) q^2 (Lemma 3'').
"""
import sympy as sp

a, b, r, rd, phi = sp.symbols('a b r rdot phi')
X = sp.symbols('X')
I = sp.I
s1 = sp.Matrix([[0, 1], [1, 0]])
s2 = sp.Matrix([[0, -I], [I, 0]])
s3 = sp.Matrix([[1, 0], [0, -1]])

ad = rd*(1/b - r/a)
bd = rd*(1/a - r/b)

# --- (1) in phi directly -------------------------------------------------------------------------------
W = -I/2*(b*sp.sin(phi)*s1 + a*sp.cos(phi)*s2 + r*s3)
Xe = sp.exp(I*phi)
Bphi = rd*((I/(4*a)*s1 - 1/(4*b)*s2)*Xe + (I/(4*a)*s1 + 1/(4*b)*s2)/Xe)
Wt = W.diff(a)*ad + W.diff(b)*bd + W.diff(r)*rd
res = Wt - Bphi.diff(phi) - (W*Bphi - Bphi*W)
res = res.applyfunc(lambda e: sp.simplify(sp.expand(e.rewrite(sp.exp))))
print('(1) W_t - B_phi - [W,B] =', res.tolist())
assert res == sp.zeros(2, 2)

# --- in X = e^{i phi} ------------------------------------------------------------------------------------
Wx = -I/2*(b*(X - 1/X)/(2*I)*s1 + a*(X + 1/X)/2*s2 + r*s3)
Amat = Wx/(I*X)
Bx = rd*((I/(4*a)*s1 - 1/(4*b)*s2)*X + (I/(4*a)*s1 + 1/(4*b)*s2)/X)
At = Amat.diff(a)*ad + Amat.diff(b)*bd + Amat.diff(r)*rd
res2 = (At - Bx.diff(X) - (Amat*Bx - Bx*Amat)).applyfunc(lambda e: sp.simplify(sp.expand(e)))
print('(1x) A_t - B_X - [A,B] =', res2.tolist())
assert res2 == sp.zeros(2, 2)

# symmetry used in the proof: W(phi+pi) = s3 W s3,  B(-X) = s3 B(X) s3
assert (W.subs(phi, phi + sp.pi) - s3*W*s3).applyfunc(sp.simplify) == sp.zeros(2, 2)
assert (Bx.subs(X, -X) - s3*Bx*s3).applyfunc(sp.simplify) == sp.zeros(2, 2)
print('symmetries W(phi+pi) = s3 W s3 and B(-X) = s3 B s3: ok')

# --- (2) V with rdot = a b, in (p, q, r) and Painleve III ----------------------------------------------------
Va, Vb, Vr = [sp.simplify(e.subs(rd, a*b)) for e in (ad, bd, rd)]
print('V = (', sp.expand(Va), ',', sp.expand(Vb), ',', sp.expand(Vr), ')')
p, q = sp.symbols('p q', positive=True)
sub = {a: p + q, b: p - q}
Vp = sp.simplify(((Va + Vb)/2).subs(sub)); Vq = sp.simplify(((Va - Vb)/2).subs(sub)); Vrr = sp.expand(Vr.subs(sub))
print('V p =', sp.factor(Vp), '  V q =', sp.factor(Vq), '  V r =', Vrr)
assert sp.simplify(Vp - (1 - r)*p) == 0 and sp.simplify(Vq - (1 + r)*q) == 0 and sp.simplify(Vrr - (p**2 - q**2)) == 0
# s = log x, x^2 = 4pq:  V(log x) = 1
assert sp.simplify((Vp/p + Vq/q)/2 - 1) == 0
# U = log(p/q): V U = -2 r;  V r = (x^2/2) sinh U with x^2 = 4pq
assert sp.simplify(Vp/p - Vq/q + 2*r) == 0
U = sp.log(p/q)
assert sp.simplify(Vrr - (4*p*q/2)*(sp.exp(U) - sp.exp(-U))/2) == 0
print('(2) V: s_t = 1, U_s = -2r, r_s = (x^2/2) sinh U  ->  U_xx + U_x/x + sinh U = 0: ok')

# E = r^2 + (a^2+b^2)/2 :  V E = a^2 + b^2
E = r**2 + (a**2 + b**2)/2
VE = sp.expand(E.diff(a)*Va + E.diff(b)*Vb + E.diff(r)*Vr)
print('V E =', VE); assert sp.simplify(VE - a**2 - b**2) == 0
# D = p^2 + (1-r)^2 :  V D = 2 (1-r) q^2
D = p**2 + (1 - r)**2
VD = sp.expand(D.diff(p)*Vp + D.diff(r)*Vrr)
assert sp.simplify(VD - 2*(1 - r)*q**2) == 0
print('V(p^2+(1-r)^2) = 2(1-r)q^2: ok')

# --- (3) brief variables rho, omega: p = cosh(rho/2)/w, q = sinh(rho/2)/w -----------------------------------
rho, w = sp.symbols('rho omega', positive=True)
# solve rho_s, w_s from p_s, q_s:  p_s = (1-r) p, q_s = (1+r) q
rs, ws = sp.symbols('rs ws')
P = sp.cosh(rho/2)/w; Q = sp.sinh(rho/2)/w
eqs = [sp.diff(P, rho)*rs + sp.diff(P, w)*ws - (1 - r)*P, sp.diff(Q, rho)*rs + sp.diff(Q, w)*ws - (1 + r)*Q]
sol = sp.solve(eqs, [rs, ws], dict=True)[0]
rho_s = sp.simplify(sol[rs].rewrite(sp.exp)); logw_s = sp.simplify((sol[ws]/w).rewrite(sp.exp))
print('rho_s - 2 r sinh rho =', sp.simplify(rho_s - 2*r*sp.sinh(rho).rewrite(sp.exp)))
print('(log w)_s - (r cosh rho - 1) =', sp.simplify(logw_s - (r*sp.cosh(rho) - 1).rewrite(sp.exp)))
print('r_s - 1/w^2 =', sp.simplify((P**2 - Q**2) - 1/w**2))

# --- (4) (A, r, y) form: A = cosh rho, y = w^2; divide by r_s = 1/y ----------------------------------------------
Aa, y = sp.symbols('A y', positive=True)
A_s = sp.sinh(rho)*2*r*sp.sinh(rho)        # = 2 r (A^2-1)
y_s = 2*w**2*(r*sp.cosh(rho) - 1)
print('(4) A_s/r_s =', sp.simplify((A_s*w**2).rewrite(sp.exp) - (2*r*(sp.cosh(rho)**2 - 1)*w**2).rewrite(sp.exp)),
      '(difference to 2 r y (A^2-1)),  y_s/r_s - (-2 y^2 (1 - r A)) =',
      sp.simplify(y_s*w**2 + 2*w**4*(1 - r*sp.cosh(rho))))
# contact form eta = dU + 2 r ds in (A, y):  U = arccoth A, s = (1/2) log(2 sqrt(A^2-1)/y)
Ufun = sp.atanh(1/Aa); sfun = sp.log(2*sp.sqrt(Aa**2 - 1)/y)/2
etaA = sp.simplify(sp.diff(Ufun, Aa) + 2*r*sp.diff(sfun, Aa)); etay = sp.simplify(2*r*sp.diff(sfun, y))
print('eta_A =', sp.factor(etaA), ' expected', sp.factor(-(1 - r*Aa)/(Aa**2 - 1)))
print('eta_y =', sp.factor(etay), ' expected', sp.factor(-r/y))
assert sp.simplify(etaA + (1 - r*Aa)/(Aa**2 - 1)) == 0 and sp.simplify(etay + r/y) == 0
print('ALL PASS')
