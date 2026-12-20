# Congruent lines in class K: every QS band is symmetric

M302, 20 Dec 2026. Evidence level: **CLAIM** (written proof, internally checked). Exact checks of the algebra:
`code/circles.py` -> `code/circles.txt` (circles, ALL PASS) and `code/congruent.py` -> `code/congruent.txt`
(general identities, ALL PASS). Square brackets [4b], [c1c], ... cite the check lines: plain numbers refer to
circles.txt and "c" numbers to congruent.txt.

## Theorem

Let B be a field of class K on a band: constant pressure, force-free, closed lines, zero shear. Take a line-time
chart X(s, sig, tau), s in (s1, s2), sig in R/2pi, tau in R/T0, with X_tau = B/F, F = |B|^2 = |X_tau|^-2 (M183
Proposition A). The band tori are S_s = {s = const}. Assume:

1. **Congruent lines.** X(s,sig,tau) = g(s,sig) Y(s,tau), with g smooth into SE(3) and every Y(s,.) a closed immersed
   curve. Closing up with g(s, sig+2pi) = g(s,sig) h_s^-j is allowed when h_s is a symmetry of the parametrized
   curve.
2. **QS.** Every S_s is a T-type QS torus (M183 (1.1)), and |B| is nonconstant on it (the brief's property 2).

Then there are an open set U' in the band and a nonzero Euclidean Killing field zeta with [zeta, B] = 0 on U'.
U' can be taken to be a subshell, the union of the S_s over an s-interval, and zeta is a rotation: its time-2pi flow
maps every line into itself.

No analyticity is assumed. The helicity is arbitrary, and the vacuum case is included. In the brief's terms, the
class fails property 3, and the failing condition is named in §7.

## 0. Set-up

**Conditions of class K** (M183 Proposition A): omega = F det DX and beta_i = F <X_tau, X_i> do not depend on tau.
Then lambda = d beta / omega. Write xi^s = g^-1 d_s g and xi^sig = g^-1 d_sig g in se(3), as pairs (Om; w) acting by
x -> Om x x + w. The bracket is the commutator of the 4x4 hats [c1a]. Maurer-Cartan (MC):
d_s xi^sig - d_sig xi^s + [xi^s, xi^sig] = 0 [0]. With G = |Y_tau|^2 and L(xi) = <Y_tau, xi Y>/G:

- (a) L(xi^sig) = beta_sig;
- (b) L(xi^s) = beta_s - q, where q = <Y_tau, Y_s>/G is a function of (s, tau);
- (c) det[xi^s Y + Y_s, xi^sig Y, Y_tau]/G = omega_{s sig}.

ker L is the space of Killing fields normal to the curve.

**Band normalization.** F = 1/G is a function of (s, tau) only, and it is nonconstant in tau. So
F(s, tau + k(sig)) = F(s, tau) puts k(sig) - k(sig0) in the period group of F(s,.), which is discrete. Hence k is
constant, and (1.1), k' = beta_sig + ((MG+NI)/(M iota - N)) alpha', gives beta_sig = c(s) alpha'. Here
alpha' = omega_{s sig}/<omega_{s sig}> > 0 by the brief's remark. Two cases:

- **Case B** (c != 0): reparametrize sigma on each torus by int beta_sig dsig / I. Then beta_sig = I(s) != 0 and
  omega_{s sig} = Om(s) != 0, and lambda = (I' - d_sig beta_s)/Om.
- **Case A** (c = 0): beta_sig = 0 identically, and lambda = -d_sig beta_s/omega.

**Lemma S (symmetry criterion).** Suppose d_sig xi^sig = d_sig xi^s = 0 on an open set. Then zeta := Ad_g xi^sig is
constant, X_sig = zeta(X), and [zeta, B] = 0 there.

*Proof.* d(Ad_g x) = Ad_g(dx + [g^-1 dg, x]). So d_sig zeta = Ad_g d_sig xi^sig = 0 and
d_s zeta = Ad_g(d_s xi^sig + [xi^s, xi^sig]) = Ad_g d_sig xi^s = 0. Also X_sig = (d_sig g g^-1)(X) = zeta(X). So the
flow phi_t of zeta satisfies phi_t(X(s,sig,tau)) = X(s,sig+t,tau). Differentiating in tau, phi_t maps X_tau to X_tau,
hence B = X_tau/|X_tau|^2 to B. []

**Localization.** We may shrink to an open s-interval on which each of the following is constant: dim ker L (upper
semicontinuous), planarity, the type of the kernel generator (screw or rotation; nonzero pitch is an open
condition), and the collinear/non-collinear alternative of §3.2. A symmetry on an open subset is all that is needed.

## 1. Kernel lemma

**Lemma K.** Let Y be a closed immersed curve. Then dim ker L is 0, 1 or 3, and it is 3 exactly when Y is planar; in
that case ker L = p_Pi, the rotations about lines in the plane Pi together with the translations normal to Pi. If
dim ker L = 1, the generator eta1 is either:
- a screw of nonzero pitch, and the curve is Legendrian for r^2 dphi + pitch dz; or
- a pure rotation, and the curve lies in meridian half-planes of its axis and meets the axis. This needs a non-analytic
  curve.

*Proof.* Take xi in ker L, so <Y_tau, xi Y> = 0. Differentiating, and using <Y_tau, Om x Y_tau> = 0, gives
<Y_tautau, xi Y> = 0. So xi Y is binormal wherever the curvature is nonzero.

Let V be a 2-dimensional subspace of ker L. Let U2 be the set of parameters where the values of V at Y span a plane.
U2 is open, and the curvature is 0 on it. On the closed complement Z, some nonzero xi_t in V vanishes at Y(t), so
xi_t is a pure rotation about a line through Y(t). The pitch <Om, w> is a quadratic form on V. Two cases:

- **The pitch vanishes for at most two lines of V.** Then Z lies in at most two lines. The curvature vanishes on U2
  and on the interior of Z, a dense set, so the curve is straight. A closed curve cannot be straight.
- **The pitch vanishes on all of V.** Polarizing, any two rotation axes in V meet or are parallel. All axes then lie
  in one plane Pi, every translation in V is normal to Pi, so V lies in p_Pi and Z lies in Pi. A component of U2 is a
  straight segment whose two endpoints lie in Z (they are distinct points, because the curve is immersed), so the
  segment lies in Pi. Hence Y lies in Pi.

So dim ker L >= 2 implies planar. A planar curve that is not straight has ker L = p_Pi exactly: on an arc with
nonzero curvature, an element of ker L has no in-plane velocity, and an in-plane Killing field vanishing on an arc
is 0.

Now let dim ker L = 1 with Y not planar. A translation generator would make Y planar. A pure rotation generator
gives phi_tau = 0 wherever r > 0. If the curve missed the axis, it would lie in one half-plane and be planar. So it
meets the axis. If Y were analytic, phi would be constant on an arc and Y would be planar. []

Numerical sanity check of the three dimensions on sample curves: [c6].

## 2. ker L = 0

Case A gives xi^sig = 0, so X_sig = 0: degenerate. In case B, by (a), xi0 := xi^sig/I is the unique preimage of 1,
so xi^sig = I xi0(s) does not depend on sigma. Since q does not depend on sigma, (b) gives
L(d_sig xi^s) = d_sig beta_s, so d_sig xi^s = (d_sig beta_s) xi0. Take d_sig of MC:
-(d_sig^2 beta_s) xi0 + (d_sig beta_s) I [xi0, xi0] = 0. So d_sig beta_s is constant in sigma, hence 0 by
periodicity, and d_sig xi^s = 0. Lemma S applies. []

This case uses neither (c) nor omega = Om(s).

## 3. Planar lines

Absorb an s-dependent motion into g, so that every Y(s,.) lies in Pi0 = {x3 = 0}.

### 3.1 Structure

- **Symmetric pair** [c1d]: se(3) = se(2) + p with [se2, se2] in se2, [se2, p] in p, [p, p] in se2.
- **Action of p** [c1b]: eta in p acts on Pi0 by eta x = l^eta(x) e3, with l^eta(x) = w3 + Om1 x2 - Om2 x1.
- **Bracket** [c1c]: for eps, eta in p, [eps, eta] acts on Pi0 as the in-plane field
  l^eps grad l^eta - l^eta grad l^eps. This is a rotation about the common zero of l^eps and l^eta, or a translation
  when their gradients are parallel [c1e, c1f].
- L vanishes on p. It is injective on se(2): an in-plane Killing field normal to a closed curve is 0.
- **The preimage xi0 of 1** (when 1 is a value of L): xi0 is an in-plane rotation, omega0 e3 x (Y - p) [c2b]. A
  translation w would make <Y, w> strictly increasing along a closed curve. L(xi0) = 1 says
  h := |Y_tau| = omega0 <Y - p, T x e3> [c2d], i.e. the polar angle about p is strictly monotone. So every line
  through p meets the curve.
- **The function mu** := <xi0 Y, n> = omega0 <Y - p, T> [c2c], with n = e3 x T, vanishes exactly at the critical
  points of |Y - p|. There are at least two. If mu = 0 identically, the curve is a circle about p, h is constant,
  and property 2 fails.
- **Volume** [c2a]: det[A, B, Y_tau]/G = (A_n B_3 - A_3 B_n)/h.

### 3.2 Case B

(a) gives xi^sig = I xi0 + eta with eta(s,sig) in p. By (b), q is a value of L on se(2), and
xi^s = beta_s xi0 + eps1(s) + eps with L(eps1) = -q and eps(s,sig) in p. Put nu := <eps1 Y + Y_s, n>, a function of
(s, tau). Then (c) reads

    (V)   mu (beta_s l^eta - I l^eps) + nu l^eta = Om h        along the curve.

At a zero of mu, (V) gives nu l^eta = Om h != 0. So the value of l^eta at each critical point of |Y - p| is a
function of s.

**Non-collinear critical points.** Then eta = eta(s). The set {mu != 0} contains three non-collinear points: if
not, the curve would consist of pieces of one line and arcs of circles about p, so its curvature would take values
in {0, 1/r}, hence be constant, which is excluded. So (V) determines eps = (beta_s eta + mu0(s))/I, and
xi^s = (beta_s/I) xi^sig + kappa(s). By [c5d], MC becomes d_s xi^sig + [kappa, xi^sig] = (d_sig beta_s/I) xi^sig.
The left side does not depend on sigma, so d_sig beta_s does not either, and periodicity makes it 0. Lemma S
applies.

**Collinear critical points**, on a line L_c. Then eta = eta0(s) + c(s,sig) eta1(s), where eta1 is the rotation
about L_c. If c does not depend on sigma, the previous paragraph applies. (Its argument only uses eta = eta(s).
Non-collinear points force d_sig eta = 0 at that s, so if they occur for a dense set of s in an interval, then
d_sig eta = 0 on the whole interval by continuity. Otherwise there is an open interval on which d_sig eta(s,.) is
not identically 0 for every s, and the critical points are collinear for every s. There, d_sig l^eta vanishes at the
zeros of mu, so d_sig eta lies in R eta1(s). Fix sig* with eta(s,sig*) != eta(s,0). Locally in s,
eta0 = eta(s,0), eta1 = eta(s,sig*) - eta(s,0) and c are then smooth.) Otherwise two values of c in (V) show
that l^mu1 := nu l^eta1/mu and l^mu0 := (nu l^eta0 - Om h)/mu are affine, and
eps = (beta_s eta + mu0 + c mu1)/I. MC splits into two parts:

- **(E1)**, the se(2) part: (d_sig beta_s) xi0 = (I xi0)' + I [eps1, xi0] + [mu0 + c mu1, eta0 + c eta1]/I, so
  d_sig beta_s = P_s(c) with P_s of degree at most 2.
- **(E2)**, the p part:
  eta0' + c_s eta1 + c eta1' - (d_sig beta_s/I)(eta0 + c eta1) - c_sig (beta_s eta1 + mu1)/I + [eps1, eta0 + c eta1]
  + [mu0 + c mu1, xi0] = 0.

Two sub-cases:

- **(i) mu1 and eta1 independent.** Apply a functional that vanishes on eta1 and is 1 on mu1. The terms with c_s and
  beta_s c_sig drop out, and c_sig = R_s(c) with R_s a polynomial. For fixed s, c(s,.) is a periodic solution of an
  autonomous scalar ODE, hence constant. With a twisted closing, apply this to a power of the twist. Contradiction.
- **(ii) mu1 = k eta1.** mu l^mu1 = nu l^eta1 gives (nu - k mu) l^eta1(Y) = 0, so nu = k mu off L_c. The point of
  maximal |Y - p| is a zero of mu. It is also a limit of curve points off L_c, because on a segment of L_c the
  function |Y - p| has no interior maximum. So nu = 0 there, contradicting nu l^eta = Om h != 0. []

### 3.3 Case A

xi^sig = eta lies in p. Put xi^s = eps^s + eps, with eps^s in se(2) and eps in p. The se(2) part of MC is
d_sig eps^s = [eps, eta]. Applying L gives L([eps, eta]) = d_sig beta_s.

- **d_sig beta_s != 0 somewhere.** Then 1 is a value of L. Near that point [eps, eta] = (d_sig beta_s) xi0, a
  rotation about p. By [c1c, c1e, c1f], l^eta(p) = 0 and grad l^eta != 0. The line {l^eta = 0} through p meets the
  curve. There, (c) with I = 0, omega h = <eps^s Y + Y_s, n> l^eta, gives omega h = 0: contradiction. So
  d_sig beta_s = 0 and lambda = 0 (vacuum).
- **Vacuum is symmetric.**
  1. eps^s = eps^s(s) is the unique preimage of beta_s(s) - q. So [eps, eta] = 0, and l^eps is proportional to l^eta:
     eps = f eta.
  2. (c) gives l^eta(Y) = omega h / nu~, with nu~ = <eps^s Y + Y_s, n> independent of sigma. So
     eta = omega(s,sig) etahat(s).
  3. The p part of MC gives etahat' + [eps^s, etahat] = r(s) etahat.
  4. Hence zetahat := Ad_g etahat satisfies d_sig zetahat = Ad_g [xi^sig, etahat] = 0 and
     d_s zetahat = Ad_g(etahat' + [xi^s, etahat]) = r zetahat. So zetahat = e^{R(s)} zetahat0.
  5. X_sig = omega e^R zetahat0(X), with a factor that does not depend on tau. The flow of zetahat0 therefore moves
     each point along sigma at fixed (s, tau), the same way for all tau. As in Lemma S, [zetahat0, B] = 0. []

## 4. Non-planar lines, kernel a screw eta1

**Case A.** xi^sig = a eta1, so g(s,sig) = g(s,0) exp(A eta1) with A = int a. The screw exp(A(2pi) eta1) maps the
compact curve to itself, so its translation part is 0 and A(2pi) = 0. Then a vanishes somewhere, where X_sig = 0:
degenerate.

**Case B.** xi^sig = I xi0 + c eta1 and xi^s = beta_s xi0 + xi1(s) + d eta1, with L(xi0) = 1 and L(xi1) = -q.

**c independent of sigma.** Put d' = d_sig d. Taking d_sig of MC gives
-(d_sig^2 beta_s) xi0 - (d_sig d') eta1 + (c d_sig beta_s - d' I)[xi0, eta1] = 0. A 2-dimensional non-abelian algebra
has a basis with [u, v] = v, so ad_u would have the eigenvalue 1. But ad_xi has characteristic polynomial
x^2 (x^2 + |Om|^2)^2 [c3a]. So either [xi0, eta1] is independent of xi0 and eta1, or [xi0, eta1] = 0. In both cases
d_sig beta_s = d' = 0 (periodicity), d_sig xi^s = 0, and Lemma S applies.

**c varying.** Put u0 = xi0 Y, u1 = eta1 Y, u2 = xi1 Y + Y_s, Dij = det[ui, uj, Y_tau].

1. **Volume.** (c) reads (c beta_s - d I) D01 + c D21 + I D20 = Om G [c5a]. If D01 = 0 identically, then
   u0 lies in span(u1, Y_tau), two values of c give D21 = 0, and then D20 = 0 and Om G = 0: impossible. Two values
   of c give D21 = kappa(s) D01, so u2 = kappa u0 + mu u1 + nu Y_tau. Here mu and nu are smooth, because u1 has no
   zeros and is normal to Y_tau. Then [c5b] gives (A0 - I mu) D01 = Om G, with A0 = c beta_s - d I + c kappa. A0 does
   not depend on sigma, and A0 - I mu != 0.
2. **MC** [c5c]: Xi0 + c Xi1 + (c_s - d_sig) eta1 - (d_sig beta_s) xi0 = 0, where
   Xi0 = (I xi0)' + I [xi1, xi0] + A0 [xi0, eta1], Xi1 = eta1' - [rho, eta1] and rho = kappa xi0 - xi1. Two values of
   c put Xi0 and Xi1 in span(xi0, eta1).
3. **Transport identity** [c4]: d_s <Y_tau, eta1 Y> = <Y_tau, (eta1' - [rho, eta1]) Y> + mu_tau |eta1 Y|^2
   + d_tau(nu <Y_tau, eta1 Y>), where Y_s = rho Y + mu eta1 Y + nu Y_tau. Since <Y_tau, eta1 Y> = 0 identically,
   a G + mu_tau |eta1 Y|^2 = 0, with a = L(Xi1) a constant. Integrating over a period gives a = 0, so mu = mu(s).
4. **Fixed shape.** Y_s = (rho + mu eta1) Y + nu Y_tau. Absorb the rigid motion into g, so that Y_s = nu Y_tau.
   Then (xi1 - kappa xi0 - mu eta1) Y is tangent to the curve. A Killing field tangent to a closed non-planar curve
   is 0: an orbit of a screw or a translation is not closed, and an orbit of a rotation is a circle. So
   nu = q = -L(xi1) = -kappa(s).
5. **Section change.** A section change gives Y = Y0(tau). Then xi0 and eta1 can be taken constant, kappa = 0,
   rho = -mu eta1, Xi1 = 0 and Xi0 = I' xi0 + (A0 - I mu)[xi0, eta1].
6. **Conclusion.** Xi0 lies in span(xi0, eta1) and A0 - I mu != 0, so [xi0, eta1] lies in that span. By [c3a] the
   algebra is abelian: [xi0, eta1] = 0. Then d_sig beta_s = I', which is periodic in sigma, hence 0, and
   lambda = 0. Both xi^sig and xi^s lie in the abelian algebra a = span(xi0, eta1), the rotations and translations
   about the screw axis. So g = g0 exp(alpha xi0 + b eta1), and the rotation contained in a maps lines to lines
   preserving tau (as in Lemma S), so it commutes with B. []

## 5. Non-planar lines, kernel a pure rotation eta1 (non-analytic curves)

Let Z be the set of parameters where the curve meets the axis, where u1 = 0. The arcs are the components of the
complement of Z. Each arc lies in a half-plane with direction e_phi and azimuthal direction e_psi.

**Case A.** X_sig = a eta1 Y = 0 on Z: degenerate.

**Case B, c constant in sigma.** As in §4.

**Case B, c varying.** Steps 1-3 of §4 hold off Z: D21 = kappa D01 everywhere, u2 = kappa u0 + mu u1 + nu Y_tau and
(A0 - I mu) D01 = Om G off Z, and a G + mu_tau f^2 = 0 off Z, where f = |eta1 Y| = |Om1| r and r is the distance to
the axis.

- **a = 0.** On an arc, mu = <w, e_psi>/(|Om1| r) with w = u2 - kappa u0 smooth. So
  mu_tau f^2 = |Om1| (<w_tau, e_psi> r - <w, e_psi> r_tau). At an arc endpoint t_k this tends to
  -|Om1| <w, e_psi> r_tau(t_k+). Hence |a| G(t_k) <= |Om1| |w| |d_tau(t_k)|, where d is the normal displacement
  from the axis.
  Points of Z are of two kinds: (i) transversal crossings (d_tau != 0), which are isolated and through which the
  curve keeps its plane; and (ii) points with d_tau = 0. If there is no type (ii) point, Z is finite and the curve
  is planar. Otherwise a type (ii) point is an arc endpoint, an endpoint of an interval of Z, or a limit of arc
  endpoints with d_tau -> 0. In every case the bound gives a = 0. So mu is constant on each arc.
- **Contradiction.** Take an arc with an endpoint t_a in Z. On it (A0 - I mu_arc) D01 = Om G with a constant left
  factor, but D01 -> 0 at t_a, because u1(t_a) = 0, while Om G(t_a) != 0. So c is constant, and the band is
  symmetric. []

This completes the proof of the theorem.

## 6. Circles: exact cross-check

For circles Y = rho(s)(cos th, sin th, 0) with the Möbius law (forced where beta_sig != 0, brief's
`circle_kernel.txt`), the whole case analysis is an exact computation in Fourier modes:

- the beta identities [2a, 2b];
- the volume modes [3a-3e];
- MC [4a-4e], including the exact elimination identity [4b]:
  I S (C row_w1 - rho S row_Om3) = -(rho S chi' - C rho')(Om1^2 + Om2^2 + I^2 S^2) - C Om1 (rho' Om1 + chi' W);
- case A [5a, 5b].

Here p = (0, rho tanh chi, 0). The critical points of |Y - p| are th = +-pi/2, which are collinear, eta1 is the
rotation about the x2-axis, and c is the tilt rate Om2.

**Circles need no congruence assumption.** Let X = Z + R rho(s,sig)(cos th, sin th, 0), and choose the section in
which v = |X_tau| = rho th_tau depends on (s, tau) only, as QS allows. The beta_sig identity reads
-w1 sin th + w2 cos th + rho Om3 + rho th_sig = beta_sig v. Then d_sig th_tau = d_tau th_sig gives
-rho_sig = beta_sig rho v_tau/v + w1 cos th + w2 sin th.
- Case A (beta_sig = 0): comparing modes in th gives rho_sig = 0.
- Case B: multiply by th_tau = v/rho and integrate over a period; this gives rho_sig = 0.
So th_tau does not depend on sigma, and the circles are congruent as parametrized curves (`NOTES.md` §1.2). Every
circle-line QS band in K is therefore symmetric.

## 7. The condition that fails

**The band condition (1.1) and the tau-independence of beta_sig fix xi^sig modulo ker L, and the Maurer-Cartan
equation (with the volume identity in the planar and non-planar cases) then forces d_sig beta_s = 0.**

Consequences:
- lambda = I'/Om is constant on each torus, so h = <lambda> - lambda = 0 in the brief's item 4;
- the frame generator is a single Killing field.

The brief's item 4 says that a rotation needs h = 0, so lambda must vary along the shell tori; congruent lines
cannot meet that. Any asymmetric shell in K needs lines whose shape varies along the torus. `NOTES.md` §4 sets up
the planar version of that class.
