# Axis rigidity: a quasisymmetric equilibrium with a zero-field axis is axisymmetric

Agent C2. Proof by hand; the two algebraic steps are re-checked exactly in `check_strain_form.py`
(Step 4) and `check_induction.py` (Step 6, output in `check_induction_output.txt`).

## Statement

Let `(B, p)` be smooth on a neighbourhood `N` of a closed curve `Gamma` in R^3, with
`J x B = grad p`, `div B = 0`, `J = curl B`, and

* (A1) zero-field axis: `B = 0` on `Gamma`; the normal derivative of `B` on `Gamma` is injective
  (nondegenerate); `p` has a nondegenerate transversal extremum on `Gamma` and the surfaces
  `S_p = {p = const}` are nested tori around `Gamma` with `grad p != 0` off `Gamma`;
* (A2) quasisymmetry in one-system form: there are a vector field `u` and functions `C(p), D(p)` with
  `J = -u - D(p) B`, `u = (C B + grad p x B)/B^2`, hence `div u = 0`, `[u,B] = 0`, `u.grad p = 0`,
  `u.grad|B| = 0`, `L_u B^flat = (C' - D) dp`. Zero parallel current `J.B = 0` is the case `C = D = 0`,
  `u = -J`;
* (A3) `|B|` is not constant on `S_p` for any `p != p_axis` near the axis, and `u` is smooth up to
  `Gamma`. (Both are automatic when the cross-section ellipse of Step 2 is not a circle; `u` smooth is
  automatic when `J.B = 0`. See Step 1.)

Then:

1. `Gamma` is a round circle.
2. Let `xi = d/dphi` be the rotation field about the axis of that circle. The normalised symmetry field
   `u~ = T(p) u / 2 pi` (`T` = period of the closed `u`-orbits) satisfies `u~ - xi = 0` to infinite order
   on `Gamma`. Hence all Taylor coefficients of `B` and `p` on `Gamma` are axisymmetric.
3. If `B` is real-analytic, the equilibrium is axisymmetric on the connected domain.

So the routes "zero parallel current with a zero-field axis" (lane C2) and "zero-field axis with
quasisymmetry" (lane C1) cannot give an analytic non-symmetric solution when the axis is nondegenerate.
Not covered: an axis on which `B` vanishes to higher order, a toroidal shell with no axis in the domain,
and smooth non-analytic fields (for which only statement 2, flatness, is proved).

Notation: `t` unit tangent of `Gamma`, arclength `l`, `kappa`, `tau` curvature and torsion; `x_perp`
normal displacement; `Rot` the rotation by 90 degrees in the normal plane; `S = sym grad u~`.

## Step 1. The circle action and its strain

(a) `u` and `B` are tangent to `S_p`, commute, and are independent off `Gamma` (`B x u = grad p`). So
`S_p` is `R^2/lattice` with both flows linear. If one `u`-orbit on `S_p` is not closed, all are dense and
`|B|` is constant on `S_p` (`u.grad|B| = 0`). By (A3) all `u`-orbits on every `S_p` near the axis are
closed. On `Gamma`, `u = -J = -j0 t != 0` (Step 2), so `Gamma` is a `u`-orbit. Let `Pi` be the first
return map of the `u`-flow on a normal disc. On each invariant circle it is a rotation (in the linear
coordinates) by an angle that is continuous in `p` and rational for every `p`, hence constant: `Pi^k = id`
for some `k`. Let `T` be the time of the `k`-th return; it is smooth, constant along `u`-orbits, and
constant along `B`-lines (the `B`-flow commutes with the `u`-flow). Put `u~ = (T/2 pi) u`.
All orbits of `u~` off `Gamma` have period `2 pi`.

(b) `div u~ = u.grad T / 2 pi = 0`, `[u~, B] = 0`, `u~.grad p = 0`. With `f = T/2pi`:
`L_{u~} B^flat = [f (C' - D) + C f'] dp =: k(p) dp`. If `phi_s` is the flow of `u~`, then
`d/ds phi_s^* B^flat = phi_s^*(k dp) = k dp`, so `phi_{2 pi}^* B^flat = B^flat + 2 pi k dp`; but
`phi_{2 pi} = id`, so `k = 0`. Therefore

    L_{u~} B = 0,   L_{u~} B^flat = 0,   so   S B = 0,   tr S = 0,        (1)

because `2 S(B, .) = (L_{u~} g)(B, .) = L_{u~}(B^flat) - g(L_{u~} B, .)`.
The equilibrium is Euclidean-symmetric with symmetry field `u~` iff `S = 0`.

(c) Smoothness of `u` at the axis. For `J.B = 0`, `u = -J`. In general `u = -J - D(p) B`, so one needs
`D` smooth in `p` up to the axis. `Phi = J.B` and `Psi = B^2` are smooth and `Phi = -C(p) - D(p) Psi`,
so `grad Phi x grad p = -D grad Psi x grad p`. With the notation of Step 2, the leading part of
`t.(grad Psi x grad p)` is the quadratic form `{|M x|^2, P}`, which is not zero iff the ellipse is not a
circle. Then `D` is bounded (if `D ~ a/(p - p0)`, then `C + D Psi -> 0` forces `a |M x|^2/P` constant on
the ellipse, so `a = 0`; odd orders are excluded by parity), and along any line through the axis `D` is
a quotient of smooth functions that is bounded and even, hence smooth and even in the signed radius,
hence a smooth function of `p`. For a circular cross-section, smoothness of `u` is an assumption.

## Step 2. Leading order at the axis

At `x0 in Gamma` write `B(x0 + y) = DB[y] + O(y^2)`. `DB[t] = 0`, and
`DB[y_perp] = M y_perp + (c.y_perp) t` with `M` a map of the normal plane. The Hessian of `p` is
`Hess p[y, .] = J0 x DB[y]` and `Hess p[t, .] = 0`, which gives `c.M y_perp = 0` for all `y_perp`; `M` is
injective, so `c = 0`. Hence

    B = M x_perp + O(2),  J0 = j0 t,  tr M = 0,  grad_perp P = j0 Rot M x_perp,                 (2)

where `P` is the quadratic part of `p - p_axis`. `Rot M` is symmetric (this is `tr M = 0`) and definite
(nested ellipses), so `j0 != 0`. `|B|^2 = |grad P|^2 / j0^2 + O(3)` is non-constant on the ellipses
`P = const` unless they are circles.

## Step 3. The strain vanishes on the axis

`S(x) B(x) = 0` off the axis, and `B/|B|` at `x0 + eps n` tends to `M n/|M n|`, which runs through all
unit vectors of the normal plane. By continuity `S(x0) n = 0` for all normal `n`; `S` is symmetric and
traceless, so

    S = 0 on Gamma.                                                                              (3)

So `grad u~` is antisymmetric on `Gamma`: `(v.grad) u~ = Omega x v`. With `u~ = U0 t` on `Gamma`:
`U0' = t.S t = 0`, and `d(U0 t)/dl = Omega x t` gives `Omega = U0 t x t' + w t` for a function `w(l)`.

## Step 4. First normal derivative of the strain; the axis is a circle

Let `S1[y] = y^i d_i S (x0)`; `S1[t] = 0` by (3). Order two of `S B = 0` is `S1[y] M y = 0` for normal `y`.
In blocks (normal plane, `t`): `S1[y] = [[E, s],[s^T, sigma]]`, with `E[y] M y = 0`, `s[y].M y = 0`,
`tr E + sigma = 0`, all linear in `y`.

* `E[y]` is symmetric 2x2 with kernel vector `M y`, so `|M y|^2 E[y] = eps(y) w w^T`, `w = Rot M y`,
  `eps = tr E` linear. The left side is divisible by the positive definite (irreducible) quadratic
  `|M y|^2`, the right side is a product of linear forms. So `eps = 0`, `E = 0`, `sigma = 0`.
* `s[y] = L y` with `L^T M` antisymmetric, so `L = q Rot M` for a scalar `q(l)` (2x2 algebra, using
  `M^{-T} Rot = Rot M / det M`), and `Rot M` is symmetric. So `nu'.s[nu]` is symmetric in `(nu, nu')`.

For any vector field in flat space `d_i d_j u_k = d_i S_jk + d_j S_ik - d_k S_ij`. On `Gamma`, where
`d_t S = 0` and `d_nu S = S1[nu]`:

* `(t,t,nu)`: `t^i t^j d_i d_j u~_nu = 2 d_t S_{t nu} - d_nu S_tt = 0`. The left side is the normal part
  of `(U0 t)'' - (t'.grad) u~ = U0 t'' - Omega x t' = U0 (t'' + |t'|^2 t) - w t x t'`. Its component
  along `t'` gives `t''.t' = 0`: **`kappa` is constant**. A closed curve has `kappa != 0`; then the
  component along the binormal gives **`U0 tau = w`**.
* `(nu,t,nu')`: `d_nu d_t u~_nu' = s[nu].nu' - s[nu'].nu = 0`. With `a(l) = (N.grad u~).b = w`, this
  gives `w' = -kappa (Omega x t).b = 0`: **`w` is constant**, hence `tau` is constant.

A closed curve with constant curvature and constant torsion is a round circle (`tau = 0`, `w = 0`).
Moreover the osculating Killing field `xi_0(x) = U0 t + Omega x (x - x0)` does not depend on the point
`x0` of `Gamma` (its derivative along `Gamma` is `Omega' x (x - x0) = 0`): it is the rotation about the
axis of the circle with angular velocity `U0/R0`, and `u~ - xi_0` vanishes with its first derivatives
on `Gamma`.

(For a non-closed axis the same computation gives a helix or a straight line, with the ellipse locked to
the Frenet frame; this reproduces the Salat-Kaiser result `s' = 0`, `alpha' = const` of the report.)

## Step 5. The return map is the identity

`u~` and `xi_0` agree to first order along `Gamma`, so the linearised return map is `D Pi(0) = id`.
With `Pi^k = id`: `A = (1/k) sum_{i<k} Pi^i` satisfies `A Pi = A` and `DA(0) = id`, so `Pi = id`, `k = 1`.
Hence `Gamma` itself has period `2 pi`: `U0 = R0` and `xi_0 = xi = d/dphi`.

## Step 6. Induction: `delta = u~ - xi` is flat on `Gamma`

Use cylindrical coordinates about the axis of the circle, `x = R - R0`, `y = Z`, `r^2 = x^2 + y^2`.
`S = sym grad delta`, with components

    S_RR = d_R delta_R,  S_ZZ = d_Z delta_Z,  S_RZ = (d_R delta_Z + d_Z delta_R)/2,
    S_pp = (d_phi delta_phi + delta_R)/R,
    S_Rp = (d_R delta_phi - delta_phi/R + d_phi delta_R / R)/2,  S_Zp = (d_Z delta_phi + d_phi delta_Z / R)/2.

Hypothesis `H_n` (n >= 2): `delta = O(r^n)`. `H_2` holds by Step 4. Since `xi(p) = -delta(p) = O(r^{n+1})`
and `L_xi B = -[delta, B] = O(r^n)`, `P` and `M` do not depend on `phi`. Let `delta_n` be the part of
`delta` homogeneous of degree `n` in `(x,y)` (coefficients depend on `phi`).

*Order n of `S B = 0`, order n-1 of `tr S = 0`.* The strain of order `n-1` is
`S_perp,perp = sym grad_perp delta_perp,n`, `S_perp,phi = grad_perp delta_phi,n / 2`, `S_pp = 0`. So
`(sym grad_perp delta_perp,n) M x = 0` and `div_perp delta_perp,n = 0`: a symmetric traceless 2x2 matrix
with a kernel vector vanishes, so `delta_perp,n` is a planar Killing field of degree `n >= 2`:
`delta_perp,n = 0`. And `(M x).grad_perp delta_phi,n = 0`: `delta_phi,n` is a polynomial invariant of the
elliptic linear flow, so

    delta_n = c(phi) P^m e_phi  if n = 2m,     delta_n = 0  if n is odd.                         (4)

*Period normalisation.* Along a `u~`-orbit `p` is constant and `d phi/ds = 1 + c(phi) P^m / R0 + O(r^{n+1})`.
The orbit closes after one turn in time `2 pi`, so `oint c dphi = 0`.

*Next order, n = 2m.* Order `n` of the strain: `e := S_perp,perp = sym grad_perp delta_perp,n+1`,
`S_pp = c' P^m / R0`. So `tr e = -c' P^m / R0`, and the normal components of order `n+1` of `S B = 0` are

    e M x = -(m/2) c P^{m-1} Bphi2 grad_perp P,                                                 (5)

with `Bphi2` the quadratic part of `B_phi`. Let `b^ = M x/|M x|`, `n^ = Rot b^` (so `grad P = j0 |M x| n^`).
Then `e_bb = 0`, `e_bn = -(m/2) j0 c P^{m-1} Bphi2`, `e_nn = -c' P^m / R0`. The entries of `e` are
polynomials, because `e` is the strain of the polynomial field `delta_perp,n+1`.

*Non-circular ellipse.* In principal axes `P = (alpha x^2 + gamma y^2)/2`, `alpha != gamma`,
`Q := |grad P|^2 = alpha^2 x^2 + gamma^2 y^2`, and

    Q e = P^{m-1} ( X N1 + Y N2 ),   X = -(c'/R0) P,   Y = -+(m/2) j0 c Bphi2,
    N1 = [[alpha^2 x^2, alpha gamma x y],[., gamma^2 y^2]],
    N2 = [[-2 alpha gamma x y, alpha^2 x^2 - gamma^2 y^2],[., 2 alpha gamma x y]].

`Q` is irreducible and coprime to `P`, so `Q` divides every entry of `X N1 + Y N2`. Reducing modulo `Q`
(`alpha^2 x^2 = -gamma^2 y^2`) the three entries give the single condition
`X gamma y + 2 Y alpha x = 0 (mod Q)`. With `Bphi2 = b1 x^2 + b2 x y + b3 y^2` this is

    c (b3 alpha^2 - b1 gamma^2) = 0,     c' (alpha - gamma)/(2 R0) = +- m j0 b2 c.               (6)

*Circular cross-section.* `P = alpha r^2/2`, `n^ = e_r`, `b^ = e_theta`. `e_rr = d_r delta_r = -K r^{2m}`,
`K = (c'/R0)(alpha/2)^m`, gives `delta_r = -K r^{2m+1}/(2m+1)`; `e_theta,theta = 0` gives
`d_theta delta_theta = -delta_r`, and periodicity in `theta` forces `K = 0`: `c' = 0`.

In both cases `c' = k(phi) c` with `k` smooth and periodic, so `c` is identically zero or has no zero;
with `oint c dphi = 0`, **`c = 0`**. So `delta_n = 0` and `H_{n+1}` holds. By induction `delta` vanishes
to infinite order on `Gamma`.

(The exact computation in `check_induction.py`, which also uses the `phi`-component of order `n+1`, finds
the stronger conditions `c' = 0`, `b2 c = 0`, `(b3 alpha^2 - b1 gamma^2) c = 0` for `n = 2, 4`, aligned,
tilted and circular ellipses.)

## Step 7. Conclusions

`L_xi B = -L_delta B` and `xi(p) = -delta(p)` are flat on `Gamma`: statement 2. If `B` is analytic, then
`J`, `p`, the return time `T` and `u~` are analytic (`D(p)` by Step 1c), so `delta = 0` near `Gamma` and,
by continuation, wherever `u~` is defined; then `L_xi B = 0`, `xi(p) = 0`: statement 3.

## Appendix. A regular axis is impossible for `J.B = 0`

If `B != 0` on a closed axis and `J.B = 0` with `|B|` not constant on the surfaces, the `J`-loops shrink
to points of the axis, so `u~ = 0` on `Gamma` and `(t.grad) u~ = 0`. `S B = 0` on `Gamma` reads `S t = 0`,
i.e. `grad(u~.t) = 0` on `Gamma`: the loops are untilted to first order, `x(theta) = x0 + eps n(theta) +
O(eps^2)`. `|B|` is constant on each loop, so `grad_perp |B| = 0` on the axis. Force balance on the axis
(`grad p = 0`) is `kappa N = grad_perp ln|B|`, so `kappa = 0` everywhere: the axis is straight, not closed.

## Appendix B. Strain on a regular axis of a general QS equilibrium (hand-derived, not machine-checked)

Same set-up but `B = beta0 t != 0` on `Gamma` (QA/QH-type axis, `u~ = U0 t` on it). Then `S t = 0` on
`Gamma` (so `U0' = 0`), `S = E_perp` is a symmetric traceless 2x2 block in the normal plane, and order
one of `S B = 0` gives `(d_nu S)_tt = 0`. The identity `t^i t^j d_i d_j u~_nu = 2 d_t S_{t nu} - d_nu S_tt`
with `d_t S_{t nu} = -kappa (E_perp N)_nu` gives

    E_perp = -U0 [ (ln kappa)' (N N - b b) + (tau - w/U0) (N b + b N) ],     w = t.Omega,

where `Omega` is the rotation part of `grad u~` on the axis. So on a regular axis the strain is fixed by
the axis: it vanishes iff `kappa' = 0` and the symmetry field co-rotates with the Frenet frame. This is
not an obstruction by itself (to be combined with higher orders; lane P2).

## Appendix C. Degenerate zero-field axis (partial, not proved)

If `B = B^(k) + O(r^{k+1})` with `k >= 2` and the directions of `B^(k)` span the normal plane, Step 3
still gives `S = 0` on `Gamma` provided `u~` is smooth and nonzero on `Gamma`. If moreover `B^(k)` has no
tangential component and coprime normal components, the argument of Step 4 gives `E = 0`, `sigma = 0` and
either `s = 0` or `B^(k) = f(x) M0 x` with `s[y] = q Rot M0 y`; in both cases the axis is again a round
circle. Open points: smoothness of `u~ = T(p) J / 2 pi` at such an axis (`J -> 0`, `T -> infinity` there;
for even `k` the leading tangential current is odd in `x_perp` and must vanish somewhere on each surface),
a leading tangential field `B_t^(k) = c sqrt(P^(2k))` (allowed when `P^(2k)` is a perfect square), and the
induction of Step 6.
