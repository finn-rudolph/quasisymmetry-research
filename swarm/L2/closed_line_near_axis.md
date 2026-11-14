# (W)-quasisymmetric equilibria with closed toroidal lines around a regular axis: structure and count

Agent L2. Definition: (W) = symmetry-field / triple-product form. With all field lines closed it is equivalent to
"every line of a flux surface carries the same profile of |B| along the line, up to a shift"
(`swarm/C1/zero_axis_rigidity.md`, Sec. 0). It is weaker than the Boozer form (B). Nothing here concerns (B).

## 1. Closed-line form of the equations (proved; code check `reform_check.py`)

Coordinates `(rho, th, z)`: `th` = field-line time angle, `2 pi` per closure, `z` labels the lines on a surface,
`B = lam(rho) X_th`, `p = p(rho)`, `E = |X_th|^2`, `g_ij = X_i . X_j`, `Jac = det(X_rho, X_th, X_z)`.
(W) gauge (shift `th` along each line): `E = E(rho, th)`. Then MHS + (W) is equivalent to

    (a) d_z E = 0,   (b) d_th g_thz = 0,   (c) d_th Jac = 0,   (d') d_th d_z g_rho,th = 0,
    (e) the z-mean of the radial balance  -lam [d_rho(lam E) - d_th(lam g_rho,th)] = p'(rho).

Proof. `div B = 0` is `d_th(lam Jac) = 0`, i.e. (c). With `B^flat = lam (E dth + g_rho,th drho + g_thz dz)` and
`F = d B^flat`: `(J x B)_z = lam F_thz`, `(J x B)_rho = -lam F_rho,th`, `(J x B)_th = 0`. Given (a), `F_thz = 0` is (b).
The Bianchi identity `d_rho F_thz + d_th F_z,rho + d_z F_rho,th = 0` gives, when (a), (b) hold,
`d_z Q4 = lam^2 d_th d_z g_rho,th` for the radial residual `Q4`; so the non-mean z-harmonics of `Q4` vanish iff (d'),
and (e) is what is left. (Generic-map identity checked exactly by sympy; the twisted elliptic pinch satisfies
(a)-(e) exactly.) This is C6's normal form for (W) (C3: `g_pt = W0(p,t) + w(p,s)`), written for a map.

## 2. Near a regular axis: one closure per turn, and no symmetric member (by hand)

On a surface `B(psi, alpha, phi) = F(psi, phi + H(psi, alpha))` (Boozer `phi`, line label `alpha`), with `F` the common
profile. Let `B0 = F(0, .)` be |B| on the axis.
* If `B0` is not constant, `H(rho, alpha) -> const` as `rho -> 0` (continuity), so `H` does not wind.
  If the lines close after `M` toroidal turns (`iota = N/M`), line `alpha` continued once around is line
  `alpha + 2 pi N/M` shifted by `2 pi`; for `M >= 2` this forces `h_1(alpha + 2 pi N/M) = h_1(alpha)` for the first-order
  shift, which removes harmonic 1, so `B_1 = 0`, i.e. `B_0 kappa X_1.n = 0` and the axis is straight. Hence `M = 1`.
* If `B0` is constant, `H` may wind (`H = alpha/N + h`); then the first-order field is the Boozer helical form and
  only constants enter per order (Garren-Boozer situation). Axisymmetric and helical closed-line equilibria lie here.
* So the branch "`B0` varies along a regular closed axis" (lead 2) contains no Euclidean-symmetric solution.

## 3. Order-by-order structure (by hand; identities checked numerically in `run_tower.py`)

`X = r0(th) + sum_{n>=1} r^n X_n(th, z)`, `X_n` a trigonometric polynomial in `z` of degree `n`, parity `n`;
`X_n = P_n + T_n t`, `sigma = |r0'| = B0/lam0`, curvature vector `kappa` (per arclength).

Order 1. (b): `sigma T_1 = c_a cos z + c_b sin z` (constants). (a): `kappa . A_perp = -c_a sigma'/sigma^3`,
`kappa . B_perp = -c_b sigma'/sigma^3` for `X_1 = A cos z + B sin z`. (c): `sigma t.(A x B)` = const. Hence the curvature
vanishes where `B0' = 0` (C1, item 10), and with `v := -sigma^3 kappa/sigma'` (smooth, non-zero) and `c_b = 0`:
`A_perp = (c/|v|) e_v + q beta e_perp`, `B_perp = beta e_perp`, `beta = -j1 |v|/(c sigma)`; one free function `q(th)`.

Order n. (b) fixes `T_n` (non-mean harmonics) algebraically, (a) then fixes `kappa . P_n` harmonic by harmonic, (c)
gives `n` algebraic conditions on `P_n`, (e) one more for even `n`. Free: `F_n = 1` (odd `n`), `2` (even `n`).
(d') at order `r^(n-1)` combined with (b) at `r^n` does not contain `X_n`:

    Phi_n := sum_{m=1}^{n-1} [ m d_z(X_m . d_th X_{n-m}) - n d_th X_m . d_z X_{n-m} ]   must not depend on th.

Identity: the top z-harmonic (`k = n`) of `Phi_n` vanishes for every `X_1..X_{n-1}`. Proof: with complex
amplitudes `Z_m` of the top harmonics, its coefficient is `(i n/2) sum_m [m Z_m.Z'_{n-m} - (n-m) Z'_m.Z_{n-m}]`,
and the substitution `m -> n-m` in the second sum cancels the first. Hence `C_n = n - 1` function conditions.
`Phi_2 = A.B' - A'.B` = const is the ellipse equation: `beta^2 q' = 2 j1 tau_v - K`; it is LINEAR (iota = N is built
in), and periodicity fixes `K`, the on-axis current. So closure of the lines costs nothing at first order.

Pointwise conditions: where `kappa = 0` (at least two points), (a) gives one scalar condition per harmonic on lower
orders (no division by `kappa` possible). Finite in number per order.

Count (functions of `th`; data = axis 2 + `B0` profile 1):

    after Phi_n:   n = 2: 3,  3: 3,  4: 1,  5: -1,  6: -5,  7: -9

The same numbers follow from a Garren-Boozer count in Boozer coordinates (generic order `n` admits two free
harmonics of `B_n`; (W) prescribes all `n+1` harmonics up to constants for odd `n`, all but the mean for even `n`).
Heuristic: consistent through order 3, overdetermined from order 4 (condition `Phi_5`).

Reflection-symmetric subclass (planar axis, `X(th,-z) = R X(th,z)`): `Phi_n` is odd in `z`, so only sine harmonics
are conditions; data 2, `F_n = 0, 1` (odd, even), `C_n = floor((n-1)/2)`; count after `Phi_n`:
`2, 2, 1, 0, -2, -4` for `n = 2..7`: overdetermined from `Phi_6`.

## 4. Numerical confirmation of the count (rank_random.py, rank_random.txt)

Galerkin discretisation (`tower.py`: Cartesian components, `th`-modes `<= nf`, residuals projected on the same
modes), Jacobian at random points. A function count `F` shows up as a change of the null dimension by `2F` per unit
of `nf` (the constants are an `nf`-independent offset). Ranks with singular-value gaps `1e9..1e11`:

    class, system                         nf = 6    8     10     reading
    general, orders <= 3 + Phi_4          null 22   26    30     +1 function
    general, orders <= 4 + Phi_5          null 5    1     0 (3 excess rows)   -1 function
    planar,  orders <= 4 + Phi_5          null 9    9     9       0
    planar,  orders <= 5 (no Phi_6)       null 12   12            0
    planar,  orders <= 5 + Phi_6          Phi_6 rows: 12 absorbed, excess 12 -> 20   -2 functions

Row dependencies beyond the top-harmonic identities: 3 (an `nf`-independent number), so there are no further
algebraic identities among the equations. What this does NOT show: that the nonlinear system has no solution
(an identity could hold only on the solution set of the lower orders). A test of that: Galerkin solves at `nf`
where the discrete count is negative (general class, `N = 4`, `nf >= 10`), see NOTES.

## 5. Caveat on the Galerkin solves

Galerkin solutions exist whenever the discrete count allows, but they ignore the pointwise conditions at the
inflection points (order 2: `Z.Z'' = 0` at each inflection, `Z = A - iB`), so a Galerkin solution need not
approximate a smooth solution. Oversampled least squares (all `th`-modes up to `3 nf`) tests smooth solvability,
but already at order 1 its floor decays slowly with `nf` for the axes tried (figure-8: 2e-4 at nf = 8, 5.6e-5 at
nf = 12), so a floor at order 4 cannot yet be separated from truncation.

## 6. Status
First-order formulas checked symbolically (`first_order_check.py`). The count (Sec. 3) is confirmed as a linear
count (Sec. 4). A nonlinear confirmation (a resolved floor at order 4) was not obtained: Galerkin solutions ignore
the inflection-point conditions and are near-singular there (`hidden_id.py`: no clear rank gap at nf = 10), and
oversampled least squares is truncation-limited from order 1. Conclusion: heuristic, at the level of the
Garren-Boozer argument for QS. A smooth order-by-order solver (frame components, inflection points treated
analytically) would be the next step.
