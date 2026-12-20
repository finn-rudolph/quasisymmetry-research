STATUS 13:48 | now: done, returning | since last: resonant shape-flow pair explained exactly (+-i omega0; NOTES 4); single-torus linear volume test (numerical probe, rough beyond the lowest mode): no closed mode passes at regular base data; proof.md 3.2 smoothness of the collinear case added; varying shape still open | next: none (lane finished)

# M302 notes

Start 11:07 EST, deadline 15:07 EST (20 Dec 2026). Cores 12-13, 3 GB. No INBOX so far (checked 12:00, 12:15).

Deliverable reached: (N) for the brief's suggested class (congruent lines X = Z + R Y in class K). No (A0)/(A1).

## 1. Circles (brief's first test)

### 1.0 Facts used
- Class K (M183 Prop. A): chart X(s,sig,tau), X_tau = B/F, F = |B|^2 = |X_tau|^-2,
  omega = F det DX and beta_i = F <X_tau, X_i> independent of tau; lambda = d beta / omega.
- **On a band (1.1) is a condition on the field** (brief's remark, confirmed): the tori are the s-levels, so the
  label is psi(s) and the spacing angle is alpha' = omega_{s sig} / <omega_{s sig}>.
- **Congruent lines force k = const.** X = Z + R Y(s,tau) gives F = F(s,tau). Property 2 (b_s nonconstant) makes
  F nonconstant in tau, so F(s, tau + k(sig)) = F(s, tau) forces k(sig) into a discrete group: k const. With k = 0,
  (1.1) reads beta_sig = c(s) alpha', i.e. beta_sig / omega_{s sig} constant on each torus (any helicity; for
  curves with a discrete symmetry h, g(s,sig+2pi) = g(s,sig) h^-j and the same local statement holds).
  Case B (I != 0): normalize sigma so that beta_sig = I(s); then omega = Om(s). Case A (I = 0): beta_sig = 0.
- If F is constant on a torus (uniform speed, e.g. chi = 0 below) property 2 fails there: such tori are not
  allowed, so nothing more is needed for them.

### 1.1 Congruent circles: excluded — exact check `code/circles.py` -> `code/circles.txt` (ALL PASS, exit 0)
Y = rho(s)(cos th, sin th, 0), th_tau = d - c sin th (brief). Equal period: d = Lam cosh chi(s), c = Lam sinh chi(s),
Lam constant. Then th = boost_{chi(s)}(Lam tau) and th_s = chi' cos th (after a section change tau -> tau + k(s)),
|B| = (cosh chi + sinh chi sin(Lam tau))/(rho Lam): one harmonic in phi_B = Lam tau. [1a-1c]
On s-intervals with chi != 0 (chi = 0 on an interval violates property 2):
- (a) beta_sig identity <=> xi^sig = I xi0 + (Om1, Om2, 0; 0, 0, W), xi0 = (0,0,C; rho S, 0, 0),
  C = Lam cosh chi, S = Lam sinh chi. [2a]   (b) beta_s identity <=> xi^s = beta_s xi0 + (Om1^s, Om2^s, 0; 0, -rho chi', W^s). [2b]
- (c) volume identity (degree 2 in th): cos2th, sin2th, cos th modes fix (Om1^s, Om2^s, W^s) linearly [3a,3b]; the
  constant and sin th modes give a 2x2 system for (W, rho Om1) with determinant rho^2 chi'^2 - rho'^2 and right
  side Om(s) [3c,3d]; the degenerate determinant forces Om = 0 [3e]. So W, Om1 depend on s only; only Om2 is free.
- MC, w2 row: Om2 (rho' Om1 + chi' W)/(I S) = 0. [4a]
- Exact identity [4b]: I S (C row_w1 - rho S row_Om3) = -(rho S chi' - C rho')(Om1^2 + Om2^2 + I^2 S^2)
  - C Om1 (rho' Om1 + chi' W); d_sig beta_s drops out [4b', 4b''].
- If Om2 != 0 on an open set: w2 row kills the last term, so rho S chi' = C rho' there (I, S != 0); then the w2
  condition is chi'^2 (nonzero) = 0 [4c], so chi' = rho' = 0 and the sin mode gives Om sinh chi = 0 [4c']:
  contradiction. Since rho' Om1 + chi' W is a function of s, Om2 = 0 on a dense open set of s, hence everywhere.
- Om2 = 0: the Om3 row makes d_sig beta_s a function of s, hence 0 by periodicity [4d]; then d_sig xi^s =
  d_sig xi^sig = 0 [4e] and the spatial generator zeta = Ad_g xi^sig is constant: X_sig = zeta(X), [zeta, B] = 0.
  Rotation (exp(2 pi zeta) fixes each line).
- I = 0 branch: degree-2 part of the volume identity is the product of two first harmonics [5a]; both options give
  beta_s = 0 [5a, 5b], so beta = 0, lambda = 0: vacuum (and symmetric by the planar case A argument of section 2).

### 1.2 All circle lines (not assumed congruent) are congruent (CLAIM, short proof; revised 12:45)
Lines X = Z + R rho(s,sig)(cos th, sin th, 0), th = th(s,sig,tau). Section with k = 0, so the speed
v = rho th_tau = |X_tau| is a function of (s, tau) (QS), and beta_sig = I alpha'-type: case A beta_sig = 0, case B
beta_sig = I after reparametrizing sigma. Body frame: <e_th, xi^sig Y + Y_sig> rho th_tau = beta_sig v^2 reads
  -w1 sin th + w2 cos th + rho Om3 + rho th_sig = beta_sig v,
so th_sig = (beta_sig v + w1 sin th - w2 cos th)/rho - Om3. Compatibility d_sig th_tau = d_tau th_sig with
th_tau = v/rho (v sigma-independent):  -rho_sig = beta_sig rho v_tau/v + w1 cos th + w2 sin th.
- Case A: rho_sig + w1 cos th + w2 sin th = 0 for all th: rho_sig = 0, w1 = w2 = 0, th_sig = -Om3.
- Case B: multiply by th_tau = v/rho and integrate over a period: the left side gives -2 pi rho_sig, the v_tau term
  integrates to 0, the harmonics integrate to 0 (d th = th_tau d tau): rho_sig = 0.
In both cases th_tau = v/rho is sigma-independent, so th(s,sig,tau) = th(s,sig0,tau) + f(s,sig): the circles on a torus
are congruent as parametrized curves (the rotation f is absorbed into R). So every circle-line QS band in K falls
under 1.1 and section 2: symmetric. (The Möbius law is not needed for this step; it follows in case B.)

## 2. General congruent lines X = g(s,sig) Y(s,tau): every QS band in K is a rotation or vacuum (hand proof)

Notation: g in SE(3), body velocities xi^s, xi^sig = g^-1 dg, xi Y = Om x Y + w. Conditions:
(a) L(xi^sig) = beta_sig, (b) L(xi^s) = beta_s - q, q = <Y_tau,Y_s>/|Y_tau|^2,
(c) volume det[xi^s Y + Y_s, xi^sig Y, Y_tau]/|Y_tau|^2 = omega, (MC) d_s xi^sig - d_sig xi^s + [xi^s, xi^sig] = 0,
with L(xi) = <Y_tau, xi Y>/|Y_tau|^2 : se(3) -> functions of tau. ker L = Killing fields normal to the curve.
Symmetry criterion: if d_sig xi^sig = d_sig xi^s = 0 then zeta = Ad_g xi^sig is constant
(d zeta = Ad_g(d_sig xi^sig dsig + d_sig xi^s ds) by MC), X_sig = zeta(X) and [zeta, B] = 0 on the band.

**Lemma K (kernel).** For a closed immersed curve, dim ker L is 0, 1 or 3. dim 3 iff the curve is planar
(ker L = p, the out-of-plane algebra). dim >= 2 implies planar.
Proof: xi in ker L gives <Y_tau, xi Y> = 0 and, differentiating, <Y_tautau, xi Y> = 0 (as <Y_tau, Om x Y_tau> = 0), so
xi Y is binormal where curvature != 0. For a 2-dim V in ker L: where the values of V at Y are independent the
curvature vanishes (open set U2, straight pieces); elsewhere (closed set Z) some nonzero member of V vanishes at Y,
i.e. is a pure rotation about an axis through Y. Either the pencil has <= 2 zero-pitch members (Z in two lines,
curvature 0 on a dense set, the closed curve would be straight: impossible) or all members have zero pitch, which
puts all their axes in one plane Pi (V in p_Pi), Z in Pi, and each straight piece of U2 has its two endpoints in
Pi, so lies in Pi: planar. dim 1 non-planar: ker L = R eta1 with eta1 a genuine screw (curve Legendrian for
r^2 dphi + h dz), or eta1 a pure rotation and the curve lies in a union of meridian half-planes of its axis,
meeting the axis (smooth, non-analytic curves only).

**Case ker L = 0.** (a): xi^sig = beta_sig xi0(s), L(xi0) = 1 (case A gives X_sig = 0). Normalized: xi^sig = I xi0,
sig-independent. (b): L(d_sig xi^s) = d_sig beta_s, so d_sig xi^s = (d_sig beta_s) xi0. d_sig(MC):
-d_sig^2 beta_s xi0 + d_sig beta_s I [xi0, xi0] = 0, so d_sig beta_s is constant in sig, hence 0 by periodicity.
Symmetric. (Uses neither the volume identity nor omega = Om(s).)

**Planar case** (curves in Pi0 = {x3 = 0} after absorbing an s-dependent motion into g). se(3) = se(2) + p,
[se2,se2] in se2, [se2,p] in p, [p,p] in se2; L vanishes on p and is injective on se(2) for closed curves. eta in p
acts on Pi0 by eta x = l^eta(x) e3 with l^eta affine; [eps, eta] for eps, eta in p is the in-plane Killing field
l^eps grad l^eta - l^eta grad l^eps [congruent.txt 1c]. L(xi0) = 1 with xi0 in se(2) forces xi0 =
rotation omega0 about a point p with polar angle about p strictly monotone along the curve (a translation would make
<Y, w> strictly monotone): h = |Y_tau| = omega0 <Y - p, T x e3>-type support function, every line through p meets
the curve. mu := <xi0 Y, n> = omega0 <Y - p, T> (n = e3 x T) vanishes exactly at critical points of |Y - p| (>= 2;
mu = 0 identically means a circle about p, F constant on the torus, excluded by property 2).
(b) in case B (and in case A where d_sig beta_s != 0, which makes 1 a value of L) gives
xi^s = beta_s xi0 + eps1(s) + eps (eps in p), L(eps1) = -q.
(V) volume: mu (beta_s l^eta - I l^eps) + nu l^eta = omega h along the curve, nu := <eps1 Y + Y_s, n>
(det[A, B, Y_tau]/|Y_tau| = A_n B_3 - A_3 B_n).
- **Case A (I = 0)**: xi^sig = eta in p. se(2) part of MC: d_sig xi^s_{se2} = [eps, eta]; applying L:
  L([eps, eta]) = d_sig beta_s, so [eps, eta] = (d_sig beta_s) xi0. Where d_sig beta_s != 0 the in-plane field
  l^eps grad l^eta - l^eta grad l^eps [congruent.txt 1c, 1e, 1f] is a rotation about p, so l^eta(p) = 0; the line
  {l^eta = 0} through p meets the curve, and there (V) gives 0 = omega h != 0. So d_sig beta_s = 0 and
  lambda = (d_s beta_sig - d_sig beta_s)/omega = 0: vacuum.
  *Vacuum case A is also symmetric.* Now xi^s_{se2} = eps^s(s) (unique preimage of beta_s(s) - q), so the se(2)
  part of MC is [eps, eta] = 0 (eps := p-part of xi^s), i.e. l^eps grad l^eta = l^eta grad l^eps, eps = f eta.
  Volume with I = 0: omega = nu~ l^eta / h, nu~ = <eps^s Y + Y_s, n>, so l^eta / omega is sig-independent on the
  curve: eta = omega(s,sig) etahat(s). The p part of MC gives etahat' + [eps^s, etahat] = r(s) etahat, so
  zetahat = Ad_g etahat has d_sig zetahat = 0, d_s zetahat = r zetahat: one fixed Killing field zetahat0 with
  X_sig = omega e^{int r} zetahat0(X), the same factor for all tau, hence [zetahat0, B] = 0. Symmetric.
- **Case B**: xi^sig = I xi0 + eta. At zeros of mu (V) gives nu l^eta = Om h != 0: the values of l^eta at the
  critical points of |Y-p| are functions of s. Non-collinear critical points: eta = eta(s); then (V) gives eps =
  (beta_s eta + mu0(s))/I, so xi^s = (beta_s/I) xi^sig + kappa(s), and MC reads d_s xi^sig - (d_sig beta_s/I) xi^sig
  + [kappa, xi^sig] = 0: d_sig beta_s is sig-independent, hence 0; symmetric. Collinear (line L_c): eta = eta0 +
  c eta1, eta1 = rotation about L_c; if c varies, (V) gives eps = (beta_s eta + mu0 + c mu1)/I with l^mu0 =
  (nu l^eta0 - Om h)/mu, l^mu1 = nu l^eta1/mu affine. se(2) part of MC (E1): d_sig beta_s = quadratic polynomial
  in c (s-coefficients). p part (E2): coefficient of c_sig is -(beta_s eta1 + mu1)/I.
  (i) mu1, eta1 independent: a functional killing eta1 gives c_sig = R_s(c), R_s polynomial: periodic solution
  of an autonomous scalar ODE, so c is constant: contradiction (back to eta = eta(s)).
  (ii) mu1 = kappa eta1: mu l^mu1 = nu l^eta1 gives (nu - kappa mu) l^eta1(Y) = 0, so nu = kappa mu off L_c. The
  maximum point of |Y - p| is a zero of mu and a limit of curve points off L_c (|Y - p| has no interior maximum on a
  segment of L_c), so nu = 0 there, contradicting nu l^eta = Om h != 0.  So the planar case is a rotation (B) or
  vacuum (A).
  (Density facts used: {mu != 0} contains three non-collinear points, since a smooth closed curve made of pieces of
  one line and arcs of circles about p has curvature in {0, 1/r}, hence constant; the curve is never inside a line.)

**Non-planar, dim ker L = 1** (ker L = R eta1).
- Case A: xi^sig = a eta1, g(s,sig) = g(s,0) exp(A eta1), A = int a. Screw: exp(A(2pi) eta1) must preserve the
  curve, so A(2pi) = 0 and a vanishes somewhere: X_sig = 0, degenerate. Pure rotation: the curve meets the axis,
  where X_sig = a eta1 Y = 0: degenerate.
- Case B: xi^sig = I xi0 + c eta1. If c is sig-independent: d_sig(MC) gives -d_sig^2 beta_s xi0 - d_sig d' eta1 +
  (c d_sig beta_s - d' I)[xi0, eta1] = 0 (d_sig xi^s = d_sig beta_s xi0 + d' eta1); span(xi0, eta1) is not a
  non-abelian subalgebra (se(3) has none: ad has no nonzero real eigenvalue [3a]). If [xi0, eta1] is independent of
  xi0, eta1, all three coefficients vanish; if [xi0, eta1] = 0, d_sig^2 beta_s = d_sig d' = 0 and periodicity gives
  d_sig beta_s = d' = 0. Either way d_sig xi^s = 0: symmetric. If c varies (re-derived 12:20; expansions exact in congruent.txt 4, 5a-5c):
  write xi^s = beta_s xi0 + xi1(s) + d eta1 (L(xi1) = -q), u0 = xi0 Y, u1 = eta1 Y, u2 = xi1 Y + Y_s,
  Dij = det[ui, uj, Y_tau], G = |Y_tau|^2. Volume [5a]: (c beta_s - d I) D01 + c D21 + I D20 = Om G.
  D01 = 0 identically would give D20 = 0 and Om G = 0; so D01 != 0 and two values of c give D21 = kappa(s) D01, i.e.
  u2 = kappa u0 + mu u1 + nu Y_tau (mu, nu smooth: a screw has no zeros, u1 is normal to Y_tau). Then [5b]
  (A0 - I mu) D01 = Om G with A0 = c beta_s - d I + c kappa independent of sig (and A0 - I mu != 0).
  MC [5c]: Xi0 + c Xi1 + (c_s - d_sig) eta1 - d_sig beta_s xi0 = 0, Xi0 = (I xi0)' + I [xi1, xi0] + A0 [xi0, eta1],
  Xi1 = eta1' - [rho, eta1], rho = kappa xi0 - xi1. Two values of c: Xi0, Xi1 in span(xi0, eta1).
  Identity [4] with <Y_tau, eta1 Y> = 0 identically: L(Xi1) G + mu_tau |eta1 Y|^2 = 0, and L(Xi1) =: a is a constant
  (L(xi0) = 1, L(eta1) = 0). Integrating mu_tau over the period: a = 0, mu = mu(s). So Y_s = (rho + mu eta1) Y + nu
  Y_tau: fixed shape. Adapted frame (absorb the motion into g): Y_s = nu Y_tau; xi1 - kappa xi0 - mu eta1 is a
  Killing field tangent to a closed non-planar curve, so 0; then nu = q = -L(xi1) = -kappa(s) and a section change
  makes Y = Y0(tau), xi0, eta1 constant, kappa = 0, rho = -mu eta1, Xi1 = 0, Xi0 = I' xi0 + (A0 - I mu)[xi0, eta1].
  So [xi0, eta1] in span(xi0, eta1): abelian [3a], [xi0, eta1] = 0, d_sig beta_s = I' (periodic, so 0): lambda = 0,
  vacuum. And xi^sig, xi^s lie in the abelian algebra a = span(xi0, eta1) (rotation + translation about the screw
  axis), g = g0 exp(a xi0 + b eta1), and the rotation in a commutes with B on the band: symmetric.
- **Pure-rotation kernel (non-analytic lines only; closed 12:30).** ker L = R eta1 with eta1 a pure rotation: the
  curve lies in meridian half-planes of the axis (phi_tau = 0 where r > 0). Case A is degenerate (X_sig = a eta1 Y = 0
  where the curve meets the axis, which it must, being non-planar). Case B with c sig-independent: symmetric (above).
  Case B with c varying: the volume step and MC step above hold verbatim off the axis set Z = {r = 0}
  (D01 != 0 identically, D21 = kappa D01 everywhere, u2 = kappa u0 + mu u1 + nu Y_tau off Z, (A0 - I mu) D01 = Om G
  off Z, Xi0, Xi1 in span(xi0, eta1), a G + mu_tau f^2 = 0 off Z with f = |eta1 Y|, a = L(Xi1) one constant).
  (1) a = 0. Write Y - o = z e + d (e the axis, d normal to it, r = |d|), w = u2 - kappa u0 (smooth). On an arc
  (half-plane direction e_phi, azimuthal e_psi constant) u1 = |Om1| r e_psi, f = |Om1| r, mu = <w, e_psi>/(|Om1| r),
  so mu_tau f^2 = |Om1| (<w_tau, e_psi> r - <w, e_psi> r_tau) -> -|Om1| <w, e_psi> r_tau at an arc endpoint t_k.
  Hence a G(t_k) = |Om1| <w(t_k), e_psi> r_tau(t_k+), and |a| G(t_k) <= |Om1| |w| |d_tau(t_k)|.
  Points of Z: (i) transversal crossings (d_tau != 0): isolated, the curve keeps its plane through them; (ii) d_tau = 0.
  If Z has no type (ii) point, Z is finite and the curve is planar: excluded. A type (ii) point is an arc endpoint
  (directly, or as an endpoint of an interval in Z), or a limit of arc endpoints t_k with d_tau(t_k) -> 0. Either
  way the bound gives a = 0. So mu is constant on each arc.
  (2) Contradiction. On an arc with endpoint t_a in Z: (A0 - I mu_arc) D01 = Om G with constant left factor, but
  D01 = det[u0, u1, Y_tau] -> 0 at t_a (u1 = 0 there) while Om G(t_a) != 0. So c cannot vary: symmetric.
  Hence the pure-rotation kernel gives no exception, and the exclusion has no gap.

**Conclusion (written proof, CLAIM; circle algebra exact).** In class K, a QS band (b_s nonconstant) with congruent
lines has a Euclidean Killing field commuting with B on an open set. (Restrict first to an open s-interval where
dim ker L, planarity and the kernel type are constant: dim ker L is upper semicontinuous, so such intervals exist.)
Consistency check with section 1: for a Möbius circle p = (0, rho tanh chi, 0), the critical points of |Y - p| are
th = +-pi/2 (collinear), eta1 is the rotation about the x2-axis, and c is the tilt rate Om2 of circles.py.
The condition that fails: (1.1) + tau-independence of beta_sig put xi^sig in I xi0 + ker L, and the Maurer-Cartan
integrability (with the volume identity in the planar/Legendrian cases) forces d_sig beta_s = 0, i.e.
lambda = I'/Om constant on tori (h = <lambda> - lambda = 0, the brief's item 4) and a constant frame generator.

## 3. Construction attempts / dead ends
- Counting: a QS band in K is 4 equations (beta_sig, beta_s, omega tau-independent; F|_S = b(tau + k)) for 3
  unknown functions of 3 variables: overdetermined by one function of 3 variables, so ansatz classes must be chosen
  so the extra equation is automatic. Congruent lines make QS automatic but then MC kills the asymmetry (above).
- Self-similar (spiral similarity) fields: orbits of the similarity enter and leave any solid torus, no nested bands.
- Where a shell could still live: non-congruent lines (shape of the line varying along the torus; K not linewise
  Killing; K(|K|^2) != 0 needed by fact 6628b8e7), with F depending on sigma and k(sigma) nonconstant.

## 4. Hand-off: planar lines whose shape varies along the torus (not finished; derivation by hand, 12:40)
X = g(s,sig) Y(s,sig,tau), Y in Pi0. Section with a sigma-independent speed profile h(s,tau) = |Y_tau| (QS, k = 0),
case B normalization beta_sig = I(s), omega = Om(s) as before (1.1 is unchanged). Gauge: the in-plane part of
xi^sig can be set to 0 by g -> g k(s,sig), k in SE(2); then xi^sig = eta^sig in p. Write T = (cos th, sin th),
n = e3 x T, th_tau = h kappa. In-plane velocity V = (in-plane part of xi Y) + Y_.; tangential part beta h T, normal part N.
Compatibility d_sig Y_tau = d_tau Y_sig (T and n components): h_sig = beta h_tau - N th_tau, h th_sig = beta h th_tau + N_tau.
- Speed fixed (h_sig = 0): N_sig = I h_tau/th_tau, and the shape flows by
  th_sig = I [ th_tau + (1/h) d_tau(h_tau/th_tau) ]  (Y_sig = I W[Y], W = Y_tau + (h_tau/th_tau) n).
  Rigid (congruent) iff the bracket is a constant omega0: then W = xi0 Y (rotation about p), and mu = h_tau/th_tau
  is the mu of section 2 (check: h = -omega0 <Y - p, n> gives h_tau = h kappa mu).
- s-direction: N_s = (beta_s h_tau - h_s)/th_tau.
- Volume: omega h = N_s l^{eta^sig}(Y) - N_sig l^{eta^s}(Y), i.e.
  Om h th_tau = -h_s l1(Y) + h_tau m(Y),  l1 = l^{eta^sig}, m = beta_s l1 - I l^{eta^s} (both affine).
  So for every sigma the function h th_tau must lie in h_s Aff(Y) + h_tau Aff(Y) (6-dim), and the shape flow above
  must preserve this and be periodic modulo rigid motions; then MC (se2: d_sig eps^s = [eta^s, eta^sig];
  p: d_s eta^sig - d_sig eta^s + [eps^s, eta^sig] = 0) and d_s Y_sig = d_sig Y_s.
- At the speed-critical points (h_tau = 0, fixed in sigma): Om h th_tau = -h_s l1(Y): curvature there and the
  out-of-plane rate there are tied, but both may move with sigma, so the argument of section 2 does not close.
- The linearized shape flow about a rigid profile: phi_sig = I [phi_tau - (1/h) d_tau((h_tau/th0_tau^2) phi_tau)] is
  of mixed type (the diffusion coefficient -h_tau/(h th0_tau^2) changes sign), so sigma-periodic shape changes are
  very constrained; whether the volume condition and MC leave any is the open question.
- **Sliding sub-class (same shape, sliding speed profile; not covered by section 2).** X = g(s,sig) Y0(s, phi),
  phi = S0(s,sig) + V(s,tau) (arclength phi, V_tau = v): F = 1/v^2 is QS automatically, but the parametrized lines
  are not congruent when S0 varies (unless Y0 is a circle). beta_sig identity: <T0, xi^sig Y0>(phi) =
  beta_sig w0(phi - S0) - S0_sig, w0 = v o V^-1 (the speed as a function of the curve point). If S0 varies, the
  translates of w0 lie in the finite-dimensional space Tg + R, Tg = {<T0, zeta Y0>: zeta in se(3)} (dim <= 6), so
  w0 is a trigonometric polynomial in 2 pi phi/length, and for each frequency k present, cos and sin of
  2 pi k phi/length are tangential components of Killing fields along Y0 (plus constants). For planar Y0,
  Tg + R = span{1, cos Th, sin Th, x sin Th - y cos Th} (4-dim), so k-harmonics in arclength must lie there:
  true for circles. Partial proof (CLAIM, sketch, 12:35), planar Y0:
  * Case B: E_k = span{cos k~phi, sin k~phi} (k~ = 2 pi k/length) lies in A = span{1, cos Th, sin Th, H}. If H is
    dependent on the others, or else taking the element of the 2-dim E_k with zero H-coefficient, some
    A cos(k~ phi - a) = alpha + B cos(Th - Th1). If Th covers a full turn (turning number +-1), comparing ranges gives
    alpha = 0, |A| = |B|, so Th = Th1 +- (k~ phi - a): constant curvature, a circle. Turning number 0 (figure-eight
    type) not finished: the relation then allows g'^2 = k~^2 (1 + 2 alpha/(B(1 + cos g))), g = Th - Th1.
  * Case A: <T0, eps Y0> = -S0_sig is constant along Y0 with eps in se(2); a rotation about p gives a constant
    support function about p, hence a circle (curvature in {0, 1/r}); a translation makes <Y0, w> monotone.
    So S0 is constant unless Y0 is a circle.
  So planar sliding lines reduce to circles (then 1.2) for turning number +-1 in case B, and always in case A.
- **Numerical probe of the shape flow** (`code/shapeflow.py` -> `code/shapeflow.txt`, float64 Fourier collocation,
  N = 192; numerical, rigidity residual max|Phi - 1| ~ 1e-5): linearization L about rigid ellipse profiles
  (p = centre, omega0 = 1, a = 1, b = 0.8 and 0.6).
  * The low spectrum is purely imaginary (|Re| < 1e-6): all 16 lowest eigenvalues for b = 0.8, 6 of 16 for b = 0.6
    (higher modes there come in quadruplets +-x +-iy, the mixed-type instability). The flow is reversible (tau -> -tau
    with sigma -> -sigma for symmetric profiles), so imaginary eigenvalues are robust: sigma-periodic non-rigid
    shape oscillations exist at linear order of the shape flow alone, with the frequency tunable through I.
  * The first nonzero pair is +-i (a^2 + b^2)/(2ab) (2 pi/T0) to 8 digits. Its eigenvector is
    not an affine-plus-sliding deformation of the ellipse, and that span is not invariant (relative residuals 1.0,
    0.2-0.4), so ellipses are not preserved.
  * Explanation of that pair (hand derivation, 13:00; numerics in `code/shapevol2.txt`): it is +-i omega0. For every
    periodic th, int h n(th) F(th) dtau = 0 with F(th) = th_tau + (1/h) d_tau(h_tau/th_tau) (integrate by parts with
    T_tau = th_tau n, n_tau = -th_tau T). Linearizing at the rigid profile (F = omega0) gives
    C_n(L phi) = omega0 C_T(phi) = -omega0 J C_n(phi), with C_n(phi) = int h n phi, C_T(phi) = int h T phi and J the
    quarter turn. So the closure map C_n intertwines L with -omega0 J: +-i omega0 is always in the spectrum, with
    eigenvectors that do not close the line, and every eigenmode with nu != +-omega0 closes automatically. For the
    ellipse, T0 = int ds/support = pi (a^2 + b^2)/(ab), so omega0 = 1 is the pair above. shapevol2.txt: T0 matches
    to 8 digits, nu = 1.0000000000 (b = 0.8) and 1.0000000018 (b = 0.6), closure defects 0.84 and 0.54.
  * Consequence for the hand-off: the shape flow does not exclude planar lines with varying shape. The volume
    condition (h th_tau in h_s Aff(Y) + h_tau Aff(Y)) and MC must do it, if anything does; testing them at linear
    order needs a base congruent band with its s-dependence (h_s), which I did not construct.
- **Single-torus linear volume test** (13:00-13:45; `code/shapevol.py`, `shapevol2.py`, `shapevol3.py`,
  `shapevol4.py`, outputs `.txt`; float64, N = 160; a numerical probe, not a result). For a closed shape-flow mode
  (L phi = i nu phi, nu != +-omega0), linearize the volume condition at one torus in the co-rotating frame:
  Om h phi_tau + (h_s grad l1_0 - h_tau grad m_0) . dY[phi] must lie in
  span{h_s Aff(Y), h_tau Aff(Y), (h_tau grad m_0 - h_s grad l1_0) . c}, where dY[phi] = int h n phi and c is a
  translation. That is 8 complex unknowns against N collocation equations. The base data are left free: l1_0 and m_0
  affine, Om, and h_s from the base condition. I did not check that they come from an actual congruent band, so this
  is a necessary test on a larger family. The relative residual is invariant under scaling the base data.
  * Random base data (6 trials): closed-mode residuals are at least 0.57 (b = 0.8) and 0.77 (b = 0.6).
  * Gauss-Newton with l1_0 bounded away from 0 (max|a.Y| < |a0|, 40 starts; shapevol2.txt): 0.41 to 0.97. These are
    local minima. Resolution (same base data, mode recomputed at N = 128 and 224): only the lowest closed mode
    (b = 0.8, nu = 2.2269) is well resolved (|dnu| ~ 1e-5, residual changes by 1e-3). The others move by
    |dnu| ~ 3e-3 to 1e-2, and their residuals change by up to 8e-2. So all statements below are rough beyond the
    lowest mode.
  * Nelder-Mead with guard min|l1_0| >= g max|l1_0| (shapevol.txt, shapevol3.txt): for g = 1e-3 the best residuals
    are 1.3e-3 to 0.24, and **every minimizer sits on the guard** (min|l1_0|/max|l1_0| = g exactly). For g = 0.1 the
    two lowest modes give 3.4e-2 (b = 0.8) and 1.8e-2 (b = 0.6). So small residuals appear only as l1_0 gets a zero
    on the line, where h_s = (h_tau m_0 - Om h u0)/l1_0 blows up unless the numerator also vanishes. The Nelder-Mead
    values are not monotone in g (0.24 vs 0.07 for nu = 3.76), so these searches are rough.
  * l1_0 crossing zero on the line with h_s kept smooth (numerator forced to vanish at both zeros; 45-55 chords on a
    12-point grid, 2 starts each; shapevol4.txt; h_s Fourier tail <= 6e-5): best residuals 0.13, 0.70, 0.89 (b = 0.8)
    and 0.42 (b = 0.6). The best chords are short, with max|h_s|/max|h_tau| ~ 1e3, so again near tangency.
  * Reading (heuristic): at regular base data no closed mode passed the linearized volume test in these searches.
    Small residuals occur only as the line {l1_0 = 0} approaches tangency to the profile, where h_s becomes singular.
    The searches are not exhaustive (local optimizers, a 6-parameter base family, two ellipses, one torus, linear
    order), so **varying shape is not excluded**. The next step is to replace the free base data with an actual
    congruent band (from the planar case B of section 2) and to add MC.
  * Heuristic remark, not checked: at one torus the free base family may already be the realizable one. In the
    original gauge the base condition of section 2 reads nu l^eta - mu l^mu0 = Om h, with l^eta and l^mu0 affine
    and free. Any normal velocity nu of the s-family of curves is realizable, with p(s) free. The open points are
    the dictionary between nu and h_s in the co-rotating gauge, and whether the tau-period may vary with s.
  * Runs stopped by limits: shapevol3 (900 s) stopped before its last mode (b = 0.6, nu ~ 3.53). That mode is not
    resolved in N anyway: its frequency moves by ~0.2 between N = 128, 160 and 224 (shapevol2.txt). Earlier, larger
    versions of shapevol3 (1200 s) and shapevol4 (580 s) were stopped with no output; I reran them smaller (noted in
    their docstrings).
