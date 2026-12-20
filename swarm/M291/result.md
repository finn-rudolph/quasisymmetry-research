# M291 result: explicit pieces, parameter dependence and design reading of the fourth-order vacuum barrier

Subject: X166's uniform fourth-order vacuum residual [cb049dac] (with the jet theorem [365e972e]): on three
regular vacuum tori, 2 pi psi_i = pi a^2 t_i, max_i E_(1,N_i) >= C1 a^4 for a < a0, E = ||K(1/|B|)||_2/||1/|B|||_2,
K = N d_theta + d_phi in Boozer angles. Lane M291, 20 Dec 2026, 10:36-14:36 EST. All runs went through `swarm/sw run`
on cores 12-13. Float64 numbers are evidence only. Evidence levels: proved / exact / CLAIM / numerical / heuristic.

## Summary (most important first)
1. **Units slip in BRIEF_NOTES' design reading (numerical, checked).** M13's floor "~3e-5 rho^4" [358b7994] has rho in
   units of Delta, the OUTBOARD axis-to-boundary distance at phi = 0 (Delta = 0.085-0.088 = 0.087 R for precise QA).
   It is not in units of R. In the brief's statistic the floor is E = 0.5-0.7 eps_B^4 in mirror units
   (eps_B = b_(1,N)/B00 on the surface), which is about 0.6-1.1e-4 at the precise-QA edge, not ~1e-8. At their
   edges, precise QA (E_edge = 3.6-5.7e-4) sits only **3.4-9x above** the extrapolated QA basin floor, and precise QH
   (2.3e-3) sits **2.5x above** the QH basin law (0.2 eps_B^3). X166's own design reading did not use M13's coefficient numerically and is unaffected.
2. **First-order transform identity (proved at first order, exact sympy check, numerical check <= 0.5% on four
   precise vacuum designs).** It is the period integral of the known omnigenous near-axis sigma equation, rewritten
   with the cross-section elongation. For a vacuum field with an elliptic closed axis, in Boozer angles,
   `(iota0 - N) oint W dphi_B = -2 oint tau w dl - oint chi' W dphi_B`, with `W = w (e + 1/e)`.
   Two consequences:
   - A torsion budget, `|iota0 - N| <= T*_w + ||chi'||_inf`.
   - An EXPLICIT first-order barrier on axes whose torsion budget is short of |w0|.

   So the nonconstructive constant of the fourth-order barrier only concerns torsion-rich axes. Making it explicit
   needs one quantitative step: "small degree-2..4 residual => small torsion" (a quantitative P5).
3. **Explicit pieces (proved).**
   - Three-radius sampling: `max_i E(r_i) >= c_samp (a/L)^4 Gamma_L - M5 a^5`. Here c_samp = 0.0305 for
     t = (1/3, 2/3, 1), 0.0596 for (1/9, 1/2, 1) and 0.082 at the optimum, which is axis plus two.
   - Closure lemma: `|tau_mean| <= eps omega L/sqrt 2`.
   - The only nonconstructive number left is the jet gap Gamma_L.
4. **Parameter dependence.**
   - (a) Proved, but nonconstructive: Gamma has a positive lower bound depending on how far the axis is from a planar
     circle. So C1 can degenerate only where the axis tends to a circle.
   - (b) Exact, from 365e972e: C1 must vanish as w0 -> 0 only on the N = 0 (QA) branch. For N != 0 a degree-3 gap
     survives at w0 = 0, so C1 stays positive.
   - (c) Exact at first order in the non-circularity: near the circle, perturbations that are QS through degree 2
     carry no O(delta^2) transform. Transform needs a breathing part that breaks QS at degree 2 together with a
     vertical wobble that breaks it at degree 3. Heuristic consequences: Gamma_min = c sqrt|w0| (R = 1), with
     c = 0.79 for round and 0.53 for elongation-2.7 near-axis surfaces, roughly e^(-1/2) for large elongation. So
     C1 ~ |w0|^(1/2), and at a fixed radius E ~ sqrt|w0| a^(5/2).
   - (d) Exact reasoning: in vacuum the trace exclusions -1 and -2 (iota0 = +-1/3, 1/2), and +2 at
     iota0 in Z \ {0}, are artefacts of the method for the true constant. Only the onset radius a0 can shrink there.
5. **What moves the floor (numerical, from one basin).**
   - The floor scales as eps_B^4 = (etabar a)^4 = ((etabar R)/A)^4. Aspect ratio and etabar R are the levers:
     at A = 4 with precise-QA etabar R, the extrapolated floor reaches precise-QA's present edge error.
   - QH basins are third order: E = 0.2 eps_B^3.
   - The transform budget is set by torsion discounted by elongation. Designs use 51-66% of T*.

## 1. Units and the design table (numerical)
Geometry (`geom.py` -> `geom.txt`):
- LP precise QA (wout lowres): R = 1.010, a = 0.168, A = 6.0, axis R(phi=0) = 1.213.
- Outboard Delta = 0.0879 = 0.087 R, inboard 0.066, half-height 0.354. The phi = 0 section is elongated (e up to 4.7).

So M13's rho in Delta units is NOT r/R, nor r/a. The slopes give the conversion: M13 has b10/rho = 0.13, precise QA
has b1/sqrt(s) = 0.105-0.11, so rho = (0.81-0.85) sqrt(s).

M13 spectra converted to E (`m13_E.py` -> `m13_E.txt`). E/rms(off-target |B|) is 5-6. The high-n modes (4,4), (5,5)
and (6,5) matter: a first hand sum that missed them gave 3.1.

| M13 run | rho_max (Delta units) | E at rho_max | E/rho^4 | eps_B | E/eps_B^4 |
|---|---|---|---|---|---|
| W0375 | .0375 | 4.03e-10 | 2.0e-4 | .0049 | 0.68 |
| W075 | .075 | 5.77e-9 | 1.8e-4 | .0098 | 0.62 |
| W15b | .15 | 7.65e-8 | 1.5e-4 | .0194 | 0.54 |
| B2 (M5) | .3 | 1.02e-6 | 1.3e-4 | .038 | 0.49 |
| QH H1 (M5, not converged) | .5 | 1.66e-4 | - | .098 | 1.8 (E/eps^3 = 0.18) |
| QH QW125 (M13) | .125 | 3.50e-6 | - | .025 | 8.8 (E/eps^3 = 0.22) |

The QA basin law in other units:
- Mirror units: E = 0.5-0.7 eps_B^4.
- Flux units: E = (0.55-1.0)e-4 s^2.
- Effective radius: E = 0.07-0.13 (r/R)^4, with r = a sqrt(s).
- Outboard distance d: E = 2.6 (d/R)^4.

BRIEF_NOTES used 3e-5 (a/R)^4 = 1e-8. Mirror units are the robust choice, because they are measured on the surface.
(`table.py`'s second B2b line, 0.25, is invalid: B2b's lines stop at rho = .175.)

Public configurations (`design.py` -> `design.txt`, `table.py` -> `table.txt`). Boozer transforms were checked:
round trip <= 1e-7, Jacobian identity <= 1e-2.
- E axis = innermost surface.
- E min (s) = smallest E over s, with its location.
- |w0|/T* is from `identity.txt`.

| config | field | nfp | N | iota0 | w0 | A | eps_B edge | E axis | E min (s) | E edge | E_edge/eps^4 | E_edge/eps^3 | abs(w0)/T* |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LPQA | vacuum | 2 | 0 | -0.420 | -0.420 | 6.0 | 0.106 | 2.4e-4 | 2.1e-5 (0.39) | 5.7e-4 | 4.5 | 0.47 | - |
| QAlp | vacuum | 2 | 0 | +0.423 | +0.423 | 6.0 | 0.111 | 1.2e-4 | 1.2e-4 | 3.6e-4 | 2.4 | 0.26 | 0.51 |
| QAreac | vacuum | 2 | 0 | +0.423 | +0.423 | 6.0 | 0.111 | 1.7e-4 | 1.7e-4 | 1.2e-3 | 8.2 | 0.91 | 0.51 |
| QHreac | vacuum | 4 | -4 | -1.238 | +2.763 | 8.0 | 0.166 | 1.0e-3 | 1.0e-3 | 2.3e-3 | 3.0 | 0.51 | 0.65 |
| QHb5 | beta 5% | 4 | -4 | -1.316 | +2.684 | 6.5 | 0.166 | 4.8e-3 | 4.7e-3 | 8.1e-3 | 11 | 1.8 | - |
| HSX | vacuum | 4 | +4 | +1.028 | -2.972 | 9.9 | 0.136 | 4.6e-2 | 4.6e-2 | 0.18 | 520 | 71 | 0.66 |
| NCSX | finite beta | 3 | 0 | +0.399 | +0.399 | 4.4 | 0.129 | 4.1e-3 | 4.1e-3 | 0.15 | 550 | 71 | (0.45) |
| LSP53 | vacuum (near-axis) | 3 | 0 | -0.299 | -0.299 | 9.9 | 0.108 | 3.0e-2 | 2.7e-2 | 9.3e-2 | 690 | 74 | - |
| QAasym | vacuum | 3 | 0 | -0.128 | -0.128 | 19.9 | 0.055 | 9.8e-3 | 7.5e-3 | 2.7e-2 | 2800 | 160 | - |
| LS54 | vacuum (near-axis, B2) | 4 | +4 | +1.144 | -2.856 | 73 | 0.020 | 1.4e-3 | 1.4e-3 | 1.4e-3 | 9800 | 190 | 0.62 |

Reading (numerical, CLAIM level). Against the M13 QA basin law (0.5-0.7 eps^4):
- Precise QA at the edge is 3.5-9x above it (QAlp 2.4, LPQA 4.5).
- The QA reactor is 12-16x above it.
- Near the axis (s = .007-.05) precise QA is 10^3-10^4 x above. QAlp's E is about 1e-4 there, which is the
  optimiser's floor, not a near-axis law.

Against the QH basin law (0.2 eps^3), the precise QH reactor is 2.5x above. Everything else is 100-10^4 x above.

Caveats:
- The basin values are upper bounds on the true constant, and they come from one basin each (QA: nfp 2,
  iota0 = 0.42; QH: nfp 4).
- The eps^4 law was fitted for eps_B <= .038. Extending it to eps_B = 0.11 at the edge is uncontrolled.

## 2. Rigorous anatomy: what is explicit, what is not

### 2a. Sampling and remainder (proved; `vander.py` -> `vander.txt`, exact sympy for rational nodes)
Setting: a smooth regular Cartesian Boozer disk, as in 365e972e. Write U = K(1/b)/||1/b|| = sum_j r^j U_j + R_5,
where U_j only carries Fourier modes |m| <= j with m = j mod 2. On r_i = a sqrt(t_i), Parseval in (theta, phi)
gives, block by block in m,
`sum_i ||U_<=4(r_i)||^2 >= lambda_m(t) sum_j a^(2j) |u_jm|^2`, where lambda_m is the smallest eigenvalue of
V_m^T V_m and (V_m)_ij = t_i^(j/2) for j in {|m|, |m|+2, .., 4}. Hence
`max_i E(r_i) >= sqrt(lambda_*(t)/3) (a/L)^4 Gamma_L - M5 a^5`, with `Gamma_L^2 = sum_{j<=4} L^(2j) ||U_j||^2` and
a <= L.

M5 bounds the fifth radial derivative of U on the tube, so it is explicit given C^5 bounds on the field near the
axis.

| nodes t | lambda_* | c_samp = sqrt(lambda_*/3) |
|---|---|---|
| (1/3, 2/3, 1) | 2.79e-3 | 0.0305 |
| (1/4, 1/2, 1) | 3.62e-3 | 0.0347 |
| (1/10, 2/5, 1) | 8.78e-3 | 0.0541 |
| (1/9, 1/2, 1) | 1.066e-2 | 0.0596 |
| optimum, t -> (0, 0.519, 1) (axis + two, as in cb049dac) | 2.036e-2 | 0.0824 |

The m = 0 block (j = 0, 2, 4) always limits. The m = 3 and m = 4 blocks have lambda >= 1.

### 2b. The first-order transform identity (proved at first order; `sigma_sym.py` -> `sigma_sym.txt`, exact)
Hypotheses:
- Smooth vacuum field B = G0 grad(phi_B), with an elliptic closed axis of curvature kappa > 0.
- Boozer jet to first order: x = r0 + r (X1 n + Y1 b) + O(r^2), with psi = Bbar r^2/2.
- The first |B| harmonic does not vanish on the axis.

Write:
- X1 = g cos u and Y1 = (c/g)(sin u + sigma cos u), with u = theta - N phi_B + chi(phi_B), c = Bbar/B0 and N any
  integer target.
- Then |B| = B0 (1 + r kappa X1) + O(r^2), so g = |B1|/(kappa B0).
- w = g^2/c = |B1|^2/(kappa^2 B0 Bbar).
- e = elongation of the first-order cross-section in the normal plane, so W := g^4/c^2 + 1 + sigma^2 = w (e + 1/e).

The theta-mean of B . d_theta x = 0 at O(r^2) is exactly
`sigma' + (iota0 - N + chi')(g^4/c^2 + 1 + sigma^2) + 2 l'_B tau g^2/c = 0`, with l'_B = G0/B0. The sympy check
confirms this. It also confirms |B|_1 = kappa B0 X1, the Jacobian c = Bbar/B0, and the reduction to the
Landreman-Sengupta sigma equation (I2 = 0) when g = etabar/kappa, c = 1, chi = 0. Integrating over the period gives

    (iota0 - N) oint w (e + 1/e) dphi_B = -2 oint tau w dl - oint chi' w (e + 1/e) dphi_B .        (T)

Consequences (proved, elementary):
- **(T1) Torsion budget.** `|iota0 - N| <= T*_w + ||chi'||_inf`, with `T*_w = oint |tau| w dl / oint w dphi_B`.
  This uses W >= 2w. QS through degree 1 (chi' = 0, B0 constant) gives `iota0 - N = -2 oint tau kappa^-2 dl /
  oint kappa^-2 (e+1/e) dphi_B`, hence |w0| <= T*. Equality holds iff the sections are round and tau has one sign.
  A planar axis (tau = 0) that is QS through degree 1 has iota0 = N.
- **(T2) Explicit first-order barrier on low-torsion axes.** Let beta = B1/B0^2 be the complex amplitude of the
  first harmonic. Then |chi'| <= |beta'|/|beta|. The degree-1 part of U is the m = +-1 mode -Re[beta' e^(i(theta - N phi_B))]/||1/B0||,
  which is orthogonal to the m = 0 and m = 2 parts. If `T*_w <= (1 - q)|w0|` with 0 < q <= 1, then (T) and
  Cauchy-Schwarz give `<|beta'|^2>^(1/2) >= q |w0| min|beta| (min W / max W)`, so on ONE torus of Boozer
  radius r
  `E(r) >= (q |w0| / sqrt 2) (min|beta| / <B0^-2>^(1/2)) (min W / max W) r - M3 r^3`.
  The prefactor is about (q|w0|/sqrt2)(W ratio) etabar for nearly constant B0. That is a first-order (!)
  explicit barrier. Every constant is a first-order datum of the field, apart from M3, which is a C^3 bound.
- **(T3) Closure lemma (explicit).** Take a closed C^3 curve of length L with |kappa - kappa_m| <= eps and
  |tau - tau_m| <= eps. Then `|tau_m| <= eps omega L / sqrt 2`, where omega = sqrt(kappa_m^2 + tau_m^2).
  Proof sketch: the Frenet frames obey |F(s) - F0(s)| <= sqrt2 eps s, because the propagators are orthogonal. The
  tangent of the constant-(kappa, tau) helix has constant component tau_m/omega along the Darboux axis, and closure
  needs oint t ds = 0.

Where the nonconstructive constant lives. The chain behind P5 is:

> E = o(r^4) => constant (kappa, tau, tilt) => closed curve, so a circle => tau = 0 => (T1) w0 = 0, a contradiction.

The quantitative version of this chain needs four steps:

| step | statement | status |
|---|---|---|
| Q1 | degree 0..4 residual <= eps_res => \|kappa - kappa_m\|, \|tau - tau_m\| <= C_P5 eps_res | OPEN: the stability of the P5 classification |
| Q2 | closure gives a small mean torsion | explicit: T3 |
| Q3 | T*_w <= max(G0/B0) (\|tau_m\| + eps), where G0/B0 = L/2pi when B0 is constant | explicit |
| Q4 | (T2) gives a first-order contradiction once T*_w < \|w0\| | explicit |

Everything outside Q1 is explicit. So **an explicit C1 is equivalent to an explicit stability constant for the vacuum
P5 classification**. Axes with a torsion deficit already have an explicit, and much stronger, first-order bound
(T2).

Literature (one standard web search plus one abstract fetch):
- The non-QS first-order equation is the sigma equation of the omnigenous / QI near-axis construction. Plunk,
  Landreman & Helander (JPP 2019) and Camacho Mata, Plunk & Jorge (JPP 2022, arXiv:2206.08417) write it as
  `sigma' + (iota - alpha')(sigma^2 + 1 + B0^2 dbar^4/4) - G0 dbar^2 (tau + I2/2) = 0`, with alpha' corresponding
  to N - chi' and a different normalisation of dbar.
- So (T) is the period integral of a known equation. Mercier's on-axis formula (torsion, rotating elongation,
  current) is the classical related result.
- The search found no explicit statement of the budget (T1), the elongation form W = w(e + 1/e), or (T2). Their
  novelty is not established either way.

### 2c. Numerical check of (T) on public axes (`identity.py` -> `identity.txt`)
Inputs:
- Axis kappa and tau from the wout m = 0 modes.
- e(phi) from the m = 1 modes of a small-s surface, mapped to the normal plane (projection along the tangent).
- w from the m = 1 Nyquist |B| modes, or the QS weight kappa^-2.
- The Boozer measure dphi_B = (B0/G0) dl.

The identity's orientation is opposite to VMEC's (Z -> -Z), so the target is -iota0_VMEC - N'.

| config | target | (A) sigma-eq., etabar from b1 slope | (B) (T) with measured e, w = \|B1\|^2/kappa^2B0 | T* | \|w0\|/T* | 2/<e+1/e>_w | <e>_w |
|---|---|---|---|---|---|---|---|
| QAlp | -0.4232 | -0.4226 (0.1%) | -0.4228 (0.1%) | 0.831 | 0.51 | 0.67 | 2.6 |
| QAreac | -0.4230 | -0.4226 (0.1%) | -0.4227 (0.1%) | 0.831 | 0.51 | 0.67 | 2.6 |
| QHreac | -2.7625 | -2.7580 (0.2%) | -2.7619 (0.0%) | 4.28 | 0.65 | 0.65 | 2.7 |
| LS54 | +2.8561 | +2.8554 (0.0%) | +2.8566 (0.0%) | 4.60 | 0.62 | 0.62 | 2.9 |
| HSX | +2.9707 | +2.9169 (1.8%) | +3.0602 (3.0%) | 4.50 | 0.66 | 0.68 | 2.6 |
| NCSX (finite beta, outside hypotheses) | -0.3463 | -0.3854 (11%) | -0.2941 (15%) | 0.77 | 0.45 | 0.70 | 2.3 |

How to read the table:
- **Precise vacuum QS designs.** (T) holds to <= 0.5%. Dropping chi' is accurate there.
- **HSX (not precisely QS).** The 2-3% errors are consistent with the dropped chi' term, but this was not verified.
  HSX's first |B| harmonic is not phase-locked to the Boozer theta.
- **Single-signed torsion (QH, LS54, HSX).** |w0|/T* equals 2/<e + 1/e>_w, as (T) requires.
- **QA.** A further 24% of T* is lost to sign changes of the axis torsion (signed/unsigned weighted torsion = 0.76).
- **Superseded scripts.** `torsion.py` and `elong.py` integrated in the cylindrical angle, giving errors of 2-10%.
  The correct Boozer measure is needed for sub-percent agreement.

## 3. Parameter dependence

**(a) Where C1 can degenerate.** Proved, nonconstructive, same compactness setting as X166: in the compact
Boozer-disk class, Gamma >= f(d_circ) with f > 0 for d_circ > 0. Here d_circ is the C^3 distance of the axis from
planar circles. Proof:
- If Gamma -> 0 along a sequence, a limit has E = o(r^4).
- In vacuum, w0 != 0 is impossible for such a limit [365e972e]. So w0 = 0, and E = o(r^3) then forces a circular axis.

So C1 degenerates only where the axis tends to a planar circle. Approaching it also forces T* -> 0 and, by (T1),
w0 -> 0 unless the degree-1 residual grows.

**(b) The w0 -> 0 limit depends on the helicity.** Exact, from 365e972e.
- At w0 = 0, E = o(r^3) forces a circle AND N = 0. So for N != 0 the jets of degree <= 3 cannot all vanish at
  w0 = 0, and by compactness Gamma stays bounded below as w0 -> 0. C1 does not vanish there, and near w0 = 0 the
  obstruction is even third order. This agrees with (a): a normal that turns N != 0 times keeps the axis away from
  the circle.
- The brief's "C1 must vanish as w0 -> 0" holds on the N = 0 (QA) branch only. There, the circular zero-transform
  examples with arbitrarily late breaking force C1 -> 0.

**(c) Rate on the QA branch.** Heuristic, built on exact ingredients.
- Exact, `circle.py` -> `circle.txt`: for B = grad(phi + delta chi), the first-order residual is
  K(1/b) = delta R (R chi_R - chi_phiphi) + O(delta^2).
- Exact: for |n| >= 2, a residual O(rho^4) (QS through degree 3) leaves no degree <= 2 content. A residual O(rho^3)
  leaves only the vertical wobble y - n^2 xy. For n = 1 only the rigid motions survive. For n = 0 only the constant
  and y survive, and y opens the axis.
- Standard: in vacuum the first-order averaged linear generator about the circle is a symmetric, traceless Hessian,
  so it is hyperbolic. The on-axis transform is therefore O(delta^2) in the non-circularity delta.
- Exact, sympy (`omega3.py` -> `omega3.txt`, n = 1..6): the O(delta^2) on-axis transform of
  B = grad(phi + delta Re[c e^(i n phi)]).
  - It includes the O(delta^2) n = 0 field, delta^2 (alpha ln R + beta Z), that closes the axis against the mean
    drift. Without it the trace of the monodromy generator is not zero; that is how `omega2.py` failed.
  - After the symmetric part is cancelled by a free O(delta^2) n = 0 Hessian, 2 pi |iota0| = delta^2 |omega|.
  - omega = a^T H conj(a) is a Hermitian form in the degree <= 2 jets only. It couples the up-down-even data
    (c00, c10, c20) with the odd data (c01, c11): H is block off-diagonal.
  - Checks: the trace vanishes after closure; omega = 0 on the n = 1 rigid motions; the rotating ellipse (x +- iy)^2
    gives |iota0| = 4 delta^2/n, the classical value.
  - Independent numerical check by direct field-line integration (`omega_check.py` -> `omega_check.txt`, n = 2).
    It finds the closed orbit by Newton on the return map, the monodromy by central differences, and the limit by
    Richardson extrapolation in delta = 2e-3, 1e-3. The results reproduce G_tot:
    - breathing + i wobble: (M - I)/delta^2 = [[-0.004, -276.49], [-12.51, -0.003]] against the sympy
      [[0, -276.46], [-12.57, 0]].
    - wobble alone and breathing alone: G = 0 to 1e-5.
    - rotating ellipse: iota0 = 7.996e-6 against the predicted 8.0e-6.

    For breathing + i wobble the symmetric part is larger than omega (det G < 0, hyperbolic). The O(delta^2) n = 0
    Hessian that cancels S is therefore needed to make the axis elliptic.
- Exact: omega vanishes on the vertical wobble, which for n >= 2 is the only low content that is QS through degree 2
  at first order (for n = 1 that content is the rigid motions, where omega = 0 as well). It also vanishes on the
  breathing mode 1 - n^2 x + n^2(n^2+1)/2 x^2 on its own (`omega3.txt`, n = 2..6). n = 0 content adds nothing to
  omega and cannot help.
  Transform needs the two in quadrature (cross term nonzero). So **near the circle, no first-order perturbation that
  is QS through degree 2 carries O(delta^2) transform.** The cheapest transform-carrying perturbations break QS at
  degree 2 (the breathing part) and at degree 3 (the wobble).
- Numerical: with flat circular surfaces and degrees 0-3 only (`omega4.txt`), inf Gamma_<=3 / sqrt|w0| (R = 1) is
  0.81 for n = 1 (rigid kernel removed), 0.79 for n = 2, 1.66 for n = 3, 2.45 for n = 4, 2.99 for n = 5 and 3.39 for
  n = 6. Mixing modes cannot do better, because omega and Gamma^2 are sums over n. So Gamma_min = 0.79 sqrt|w0|.
- Numerical, elliptical surfaces (`omega5.py` -> `omega5.txt`). A free O(delta^2) n = 0 Hessian makes the near-axis
  surfaces fixed ellipses of elongation e = exp(eta), and then 2 pi |iota0| = delta^2 |omega|/cosh(eta). Minimising
  the crude prefactor over orientation gives:

  | e | 1 | 1.65 | 2.7 | 4.5 | 7.4 | 20 |
  |---|---|---|---|---|---|---|
  | n = 2 | 0.79 | 0.66 | 0.53 | 0.39 | 0.30 | 0.18 |
  | n = 1 | 0.81 | 0.76 | 0.72 (minimum) | 0.75 | 0.82 | 1.03 |

  For n = 3 and 4 the values are larger. For large e the n = 2 value falls roughly as e^(-1/2). So
  **Gamma_min = c(e_max) sqrt|w0|**, with c = 0.79 for round sections and 0.53 at the design-like elongation 2.7. The
  elongation bound of the compact class matters for the prefactor but not for the rate.
- Heuristic consequences:
  - The sampling constant behaves as C1(w0) = c_samp Gamma_min, i.e. about (0.03-0.08) x (0.5-0.8) sqrt|w0| R^-4
    for elongation <= 2.7, on the QA branch. This is the sqrt|w0| law.
  - At a fixed small radius a, balancing the degree-2 and degree-3 costs gives inf E(a) ~ sqrt|w0| a^(5/2) over
    near-circle fields. Near the circle the true obstruction is therefore much stronger than a^4.
  - Explicit families (any choice of the optimal low content) give Gamma <~ |w0|^(1/2). So the rate is sharp within
    the perturbative regime.

Caveats:
- The Gamma_min numbers ignore surface-shape corrections above the lowest nonzero degree and degree 4. They are not a
  rigorous bound. Elliptical surfaces are included in `omega5.txt`.
- Fields that are QS through degree 3 with w0 != 0 do not exist perturbatively near grad(phi). So the a0 -> 0 constant
  (inf ||U_4|| at QS through degree 3) is NOT governed by this regime. Its w0 dependence is open.
- The ingredients are exact. Two steps are heuristic: extending the kernel to all circular limit fields, and the claim
  that minimisers approach them.

**(d) Trace exclusions.**
- Exact reasoning: the vacuum jet theorem has d = 4 for every w0 != 0, with no resonance exclusion. The exclusion
  m w0 in Z for m = 1, 2, 3 applies only with p'(0) != 0. So Gamma > 0 at iota0 = 1/2 and +-1/3, and the
  compactness constant is uniform across them.
- Accepted in cb049dac: trace -1 is already admitted by the ten weak area moments. Trace -2 (linear return -I, every
  ellipse invariant) is a conditioning artefact of the return-map route. The Boozer-disk sampling of 2a has no trace
  hypothesis at all.
- Exact reasoning: trace +2 mixes w0 -> 0, which is genuine on the QA branch only, with iota0 in Z \ {0}, where in
  vacuum C1 > 0.
- Heuristic: near low-order resonances the regular near-axis tori can disappear. At iota0 = 1/3 a nonzero resonant
  cubic term makes the axis unstable, so the onset radius a0 shrinks, roughly a0 <~ |iota0 - 1/3|/|c3|. The jet gap
  does not.

**(e) Other parameters (numerical).** In the QA basin the floor is c eps_B^4 with c = 0.5-0.7, and
eps_B = etabar a = (etabar R)/A. So:
- Aspect ratio enters as A^-4.
- etabar R enters as its fourth power. etabar R is 0.68 for precise QA and 1.5 for the QH and HSX designs; it grows
  with nfp and helicity.
- Helicity changes the order: QH basins are third order, E = 0.2 eps_B^3.
- w0 enters through (c) and through the torsion budget (T1).

## 4. The true constant, numerically
- **No independent near-axis minimisation was done.** No fourth-order vacuum near-axis code was available, and an
  M13-type continuation, which needs about 4 cores, 6 GB and 2-4 h per stall, did not fit the budget.
- **Upper bound (numerical, from one basin).** For three tori inside M13's optimised region, max_i E_i <= 0.5-0.7
  eps_B^4, with eps_B at the outer torus. So the true constant in mirror units is <= 0.5-0.7 at nfp 2,
  iota0 = 0.42. In the brief's units (a = effective radius) that is C1 <= 0.6 etabar^4, about 0.1 R^-4.
- **Lower bound (proved).** C1 >= c_samp Gamma_min L^-4 - M5 a0, with Gamma_min unknown (Q1).

M13's "3e-5 rho^4" and E are different statistics: E/rms = 5-6 for these spectra. So the brief's comparison has to go
through `m13_E.txt`, not through the bare coefficient.

## 5. Design consequences (numerical / heuristic, as marked)
- **Numerical: the barrier is not negligible for present designs.** At the edge, precise QA and precise QH are
  within 2.5-9x of the extrapolated basin floors. A precise QA at A = 4 with the same etabar R would sit at about
  0.6 (0.17)^4 = 5e-4, which equals today's precise-QA edge error. This is CLAIM level, because the eps^4 law is
  extrapolated beyond its fitted range.
- **Numerical: precise QA's error is not a fourth-order profile.**
  - QAlp is roughly flat: E = 1.2e-4 at s = .007, 1.4e-4 at .25, 1.9e-4 at .49, 3.6e-4 at the edge
    (`design.txt`).
  - LPQA has its minimum, 2e-5, at s = .39, which is its target surface.

  So the inner region is far above the floor, and a radially weighted objective could lower it there. Only the edge
  is near the barrier.
- **Exact identity, numerical values: the transform costs torsion.** With QS through degree 1,
  iota0 - N = -2 oint tau kappa^-2 dl / oint kappa^-2 (e + 1/e) dphi_B. Elongation 2.6-2.9 costs about 1/3 of the
  torsion budget, and QA loses another 1/4 to torsion sign changes. Rounder sections, or coherent torsion, give the
  same w0 with less torsion.
- **Heuristic: the barrier constant should depend on the torsion budget.** By 3(a), the barrier's existence is tied
  to the non-circularity of the axis. That suggests C1 is best parametrised by T* (or d_circ) rather than by w0. This
  is a hypothesis for a w0- and T*-scan of M13-type floors.

## 6. What failed, and its scope
- The near-circle prefactor is only crude: 0.79 for round and 0.53 for elongation-2.7 surfaces. Surface-shape
  corrections beyond the lowest nonzero degree, and degree 4, are not included. `omega.py` and `omega2.py` lacked the axis-closure term: their trace was nonzero and their omega is
  wrong. They are superseded by `omega3.py`/`omega4.py`. The truncated jets of `omega2.py` reproduce the full-jet H
  of `omega.py`, so the truncation itself is fine.
- Q1 (quantitative P5 stability) was not attempted beyond isolating it.
- No near-axis minimisation of the true constant (section 4).
- `torsion.py` and `elong.py` used the cylindrical measure. They are superseded by `identity.py`. Their 2-10%
  discrepancies were the missing dphi_B/dphi factor.
- The second B2b line of `table.txt` is invalid (rho range).
- Intermittent tool-permission denials (10:45-10:49, and single calls later) cost a few minutes. No data were
  affected.

## 7. Unfinished runs
None. Every script listed below finished, and its output file is complete.

## 8. Open problems and ideas not pursued
1. **Q1, the stability of the vacuum P5 classification.** Linearise the degree-2..4 rows about the
   constant-geometry solutions and combine the result with T3 and T2. This is the only missing step for an explicit C1.
2. **An exact near-circle prefactor.** Extend `omega5.py` with the O(delta^0) surface shapes beyond the linear
   ellipse, i.e. the level sets of the averaged O(delta^2) field-line Hamiltonian to degree 4, and include degree 4 in
   Gamma. This would turn 3(c) into a computed asymptotic lower bound on the near-circle subclass with bounded
   elongation.
3. **A w0-scan of M13-type QA floors** (iota0 = 0.2, 0.3, 0.42, 0.6), also recording T*. It would test C1 ~ |w0|^(1/2)
   against a dependence on T*.
4. **M13-type outward continuation to rho_max = 0.5-0.6.** It would test the eps_B^4 law where designs live.
5. **Converged QH stalls**, to settle third versus fourth order for QH. The jet theorem does not explain a third-order
   QH floor at w0 = 2.76.
6. **Full novelty check of (T1)/(T2)** against Mercier's formula and the Garren-Boozer / Landreman-Sengupta /
   Plunk-Landreman-Helander literature. Only a quick search was done (2b).

## Files (all in swarm/M291/)
- `geom.py`/`geom.txt`: units.
- `m13_E.py`/`m13_E.txt`: M13 spectra converted to E.
- `design.py`/`design.txt` and `table.py`/`table.txt`: design table.
- `vander.py`/`vander.txt`: sampling constants.
- `circle.py`/`circle.txt`: near-circle kernel.
- `omega3.py`/`omega3.txt` and `omega4.py`/`omega4.txt`: near-circle O(delta^2) transform form and its cost. They
  supersede `omega.py`/`omega.txt` and `omega2.py`/`omega2.txt`.
- `omega_check.py`/`omega_check.txt`: field-line integration check of G_tot.
- `omega5.py`/`omega5.txt`: prefactor on elliptical near-axis surfaces.
- `sigma_sym.py`/`sigma_sym.txt`: identity (T), exact.
- `identity.py`/`identity.txt`: (T) on design axes. It supersedes `torsion.py`/`torsion.txt` and
  `elong.py`/`elong.txt`.
- `NOTES.md`: log.
