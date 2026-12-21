# M291 result (version 2): explicit pieces, parameter dependence and design reading of the fourth-order vacuum barrier

Subject: X166's uniform fourth-order vacuum residual [cb049dac] (with the jet theorem [365e972e]): on three
regular vacuum tori, 2 pi psi_i = pi a^2 t_i, max_i E_(1,N_i) >= C1 a^4 for a < a0, E = ||K(1/|B|)||_2/||1/|B|||_2,
K = N d_theta + d_phi in Boozer angles. Lane M291, 20 Dec 2026. Version 1 (10:36-12:10 EST) is `result_1.md`. This
version (resume 1, 12:33-13:17 EST) corrects the design reading after the referee's report (`REVIEW.md`, Errors 1-7).
All runs went through `swarm/sw run` on cores 12-13. Float64 numbers are evidence only. Evidence levels: proved /
exact / CLAIM / numerical / heuristic. "ACCEPTED" marks what the referee checked. Everything the referee did not check
is marked CLAIM.

What changed against version 1:
- M13's amplitudes were divided by B00 twice (Error 1). The QH H1 row mixed E on the line at rho = 0.45 with eps_B
  scaled to rho = 0.5 (Error 2). Both are fixed in `m13_E.py`, `design.py` Part A and `table.py`, and the transcripts
  are rerun.
- QAreac is the QAlp boundary at another resolution, not a separate design (Error 3).
- The design reading is now stated as an upper bound on the floor, and so as a conditional cap on improvement, not as
  "designs sit near the barrier" (Error 4).
- "Equivalent" is replaced by "reduces to, given explicit class bounds" (Error 5). The explicit pieces are stated on
  the Boozer disk only (Error 6). (T3) carries kappa_m > eps.
- The brief's P2 reconciliation is answered in section 3(f) (Error 7).
- Section 9 drafts new text for 358b7994. The graph itself is not edited.

## Summary (most important first)
1. **Units slip in BRIEF_NOTES' design reading (numerical; the unit is ACCEPTED, the corrected numbers are the
   referee's and reproduced here).** M13's floor "~3e-5 rho^4" [358b7994] has rho in units of Delta, the OUTBOARD
   axis-to-boundary distance at phi = 0 (Delta = 0.0854 R for the DESC precise QA that M13 used). It is not in units
   of R.
   - In the brief's statistic, M13's QA stalls are E = (0.66-0.91) eps_B^4 in mirror units (eps_B = |b_(1,N)|/B00 on
     the surface), for eps_B = 0.0045-0.034 (`table.txt`).
   - Extrapolated to the precise-QA edge (eps_B = 0.106-0.111) that is about 0.7-1.4e-4, not ~1e-8. The data no
     longer suggest a floor four orders of magnitude below the designs.
   - **Direction of the bound.** M13's stalls are achieved values, so they bound the true floor from ABOVE. Comparing
     designs with them bounds the gap between a design and the true floor from BELOW:
     - Precise QA's edge E (3.6e-4 QAlp, 5.7e-4 LPQA) is at least 2.6-8x above the extrapolated QA basin law.
     - Precise QH's edge E (2.3e-3) is at least 1.3-1.5x above the law of two unconverged QH runs (0.35-0.38 eps_B^3).
   - Read as a cap: **if** M13's stall is the infimum of its basin and the eps_B^4 law extends to the edge, precise QA
     cannot lower its edge E by more than about 2.6-8x without leaving its basin.
   - Nothing yet shows that the true floor is that close. The only lower bound on it is the nonconstructive C1 > 0.
   - X166's own design reading did not use M13's coefficient numerically and is unaffected.
2. **First-order transform identity (ACCEPTED: proved at first order, exact sympy check, independent re-derivation by
   the referee, numerical check <= 0.5% on four precise vacuum designs).** It is the period integral of the known
   omnigenous near-axis sigma equation, rewritten with the cross-section elongation. For a vacuum field with an
   elliptic closed axis, in Boozer angles,
   `(iota0 - N) oint W dphi_B = -2 oint tau w dl - oint chi' W dphi_B`, with `W = w (e + 1/e)`.
   Two consequences (ACCEPTED):
   - A torsion budget, `|iota0 - N| <= T*_w + ||chi'||_inf`.
   - An EXPLICIT first-order barrier on axes whose torsion budget is short of |w0|. By (T1) it never applies to a
     field that is QS through degree 1: it is a statement about torsion-poor axes.

   So the nonconstructive constant of the fourth-order barrier only concerns torsion-rich axes. Making it explicit
   reduces to one quantitative step, given explicit class bounds: "small degree-2..4 residual => small torsion" (a
   quantitative P5, Q1).
3. **Explicit pieces (ACCEPTED), on a smooth regular Cartesian Boozer disk (filled core) only.** This is not
   cb049dac's isolated-tori setting. There the sampling goes through the trace fit and limiting ellipses, which were
   not made explicit.
   - Three-radius sampling: `max_i E(r_i) >= c_samp (a/L)^4 Gamma_L - M5 a^5`. Here c_samp = 0.0305 for
     t = (1/3, 2/3, 1), 0.0596 for (1/9, 1/2, 1) and 0.0824 at the optimum, which is axis plus two (t = 0, 0.52, 1).
     "Explicit" is relative to assumed Boozer-disk data (disk radius L, C^5 norms); these are not derived from
     cb049dac's data.
   - Closure lemma (T3): `|tau_mean| <= eps omega L/sqrt 2`, for kappa_m > eps.
   - The only nonconstructive number left is the jet gap Gamma_L. a0 is not explicit either.
4. **Parameter dependence.**
   - (a) ACCEPTED (proved, nonconstructive): Gamma has a positive lower bound depending on how far the axis is from a
     planar circle. So C1 can degenerate only where the axis tends to a circle.
   - (b) ACCEPTED (from 365e972e): C1 must vanish as w0 -> 0 only on the N = 0 (QA) branch. For N != 0 a degree-3
     gap survives at w0 = 0, so C1 stays positive.
   - (c) CLAIM (exact ingredients, not re-derived by the referee) and heuristic rate: near the circle, perturbations
     that are QS through degree 2 carry no O(delta^2) transform. Transform needs a breathing part that breaks QS at
     degree 2 together with a vertical wobble that breaks it at degree 3. Heuristic consequences: Gamma_min =
     c sqrt|w0| (R = 1), with c = 0.79 for round and 0.53 for elongation-2.7 near-axis surfaces. So C1 ~ |w0|^(1/2).
   - (d) ACCEPTED for the disk class: in vacuum the trace exclusions -1 and -2 (iota0 = +-1/3, 1/2), and +2 at
     iota0 in Z \ {0}, are artefacts of the method. CLAIM for cb049dac's isolated tori and for "only a0 shrinks".
   - (f) The P2 floor 0.10 eps^2 does not conflict with a uniform C1 (CLAIM, my reading, not checked by the referee).
     The P2 family leaves the vacuum class: p'(0) = 0.143 is frozen, the on-axis current I2 is a free unknown, and
     its eps -> 0 limit is an axisymmetric current-carrying torus with iota0 = 0.216, which is exactly QS. The
     statistic is also different: a residual of the truncated near-axis equations, not E.
5. **What moves the floor (CLAIM, numerical, from one basin each).**
   - The QA floor law scales as eps_B^4 = (etabar a)^4 = ((etabar R)/A)^4. Aspect ratio and etabar R are the
     levers: at A = 4 with precise-QA etabar R the extrapolated floor is 4.2-6.9e-4, about precise QA's present edge
     error (3.6-5.7e-4).
   - QH: E = 0.35-0.38 eps_B^3 on two unconverged runs. "Third order" is tentative.
   - The transform budget is set by torsion discounted by elongation. Designs use 51-66% of T* (ACCEPTED).

## 1. Units and the design table (numerical)
Geometry (`geom.py` -> `geom.txt`):
- LP precise QA (wout lowres): R = 1.010, a = 0.168, A = 6.0, axis R(phi=0) = 1.213.
- Outboard Delta = 0.0879 = 0.087 R, inboard 0.066, half-height 0.354. The phi = 0 section is elongated (e up to 4.7).
- M13 used the DESC precise QA, with Delta = 0.0854 R (`DEL` in its spectrum files).

So M13's rho in Delta units is NOT r/R, nor r/a. The slopes give the conversion. M13 has |b10|/rho = 0.115-0.119
(amplitudes as stored), and precise QA has b1/sqrt(s) = 0.105-0.111, so rho = (0.88-0.97) sqrt(s). The outermost
design surface therefore corresponds to rho of about 0.9-1, close to the outboard boundary at rho = 1.

**Errors 1-2 of version 1 (fixed).**
- `swarm/M13/spec3.py` l.87 stores the |B| amplitudes already divided by b00, and the row's `B00` is b00 itself
  (0.907 QA, 0.797 QH). Version 1 divided a second time, which inflated E and eps_B on the M13 side by 1.103 (QA)
  and 1.255 (QH). Since E/eps^4 scales as B00^3, the QA mirror coefficients were understated by 1.34 and the QH
  E/eps^3 by 1.57.
- For QH H1 the outermost line inside rho_max = 0.5 is at rho = 0.45. Version 1 took E there but scaled eps_B to 0.5.
  `table.py` now takes E and eps_B on the same line.
- My rerun (`m13_E.txt`, `design.txt` Part A, `table.txt`) reproduces the referee's `review/m13_E_ref.txt`: E to
  all printed digits, E/eps^k to 0.2% (`table.py` takes eps_B from the 4-digit slope).

M13 spectra converted to E (`m13_E.py` -> `m13_E.txt`, `table.py` -> `table.txt`). E/rms(off-target |B|) is 5-6 for
QA and 8-9 for QH. The high-n modes (4,4), (5,5) and (6,5) matter: a first hand sum that missed them gave 3.1.

| M13 run | outermost line rho (Delta units) | E there | E/rho^4 | eps_B there | E/eps_B^4 | E/eps_B^3 |
|---|---|---|---|---|---|---|
| W0375 | .0375 | 3.66e-10 | 1.85e-4 | .0045 | 0.91 | - |
| W075 | .075 | 5.23e-9 | 1.65e-4 | .0089 | 0.83 | - |
| W15b | .15 | 6.94e-8 | 1.37e-4 | .0176 | 0.72 | - |
| B2 (M5) | .3 | 9.24e-7 | 1.14e-4 | .0344 | 0.66 | - |
| QH H1 (M5, not converged; rho_max .5) | .45 | 1.32e-4 | - | .0702 | 5.4 | 0.38 |
| QH QW125 (M13, not converged) | .125 | 2.79e-6 | - | .0200 | 17 | 0.35 |

The second block of `spec_B2b.jsonl` (lines rho = 0.01-0.175 of the same B2 field) is a profile inside B2's
optimised band, not a stall at its own rho_max. Its E/eps^4 = 2.1 at rho = 0.175 is not a floor value
(`table.txt`, block 2).

The QA basin law is E = (0.66-0.91) eps_B^4. The local exponent from W0375 to B2 is 3.85 (E/eps^4 falls from 0.91 to
0.66), so extrapolating the trend outward gives c of about 0.55 at the edge, and the smallest-radius run gives 0.91.
The same law in other units (precise-QA calibration: b1/sqrt(s) = 0.105-0.111, etabar R = 0.63-0.67, Delta = 0.0854 R):
- Mirror units: E = (0.55-0.91) eps_B^4, edge floor 0.7-1.4e-4.
- Flux units: E = (0.7-1.4)e-4 s^2.
- Effective radius r = a sqrt(s): E = (0.09-0.18) (r/R)^4.
- Outboard distance d = rho Delta: E/rho^4 = 1.14-1.85e-4, i.e. E = 2.1-3.5 (d/R)^4.

BRIEF_NOTES used 3e-5 (a/R)^4 = 1e-8. Mirror units are the robust choice, because they are measured on the surface
on both sides and remove the Delta / a / R ambiguity.

Public configurations (`design.py` -> `design.txt`, `table.py` -> `table.txt`). Boozer transforms were checked:
round trip <= 1e-7, Jacobian identity <= 1e-2. The design-side E of the three wout files is reproduced to 3 digits by
the referee's Boozer-free route (`review/e_noboozer.txt`), and by my own run of that script on a finer 192 x 192
grid (`enb192.txt`, identical to the 128 x 128 values in all printed digits).
- E axis = innermost surface.
- E min (s) = smallest E over s, with its location.
- |w0|/T* is from `identity.txt`.

| config | field | nfp | N | iota0 | w0 | A | eps_B edge | E axis | E min (s) | E edge | E_edge/eps^4 | E_edge/eps^3 | abs(w0)/T* |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LPQA (DESC test boozmn) | vacuum | 2 | 0 | -0.420 | -0.420 | 6.0 | 0.106 | 2.4e-4 | 2.1e-5 (0.39) | 5.7e-4 | 4.5 | 0.47 | - |
| QAlp (VMEC ns = 75) | vacuum | 2 | 0 | +0.423 | +0.423 | 6.0 | 0.111 | 1.2e-4 | 1.2e-4 | 3.6e-4 | 2.4 | 0.26 | 0.51 |
| QAreac = QAlp boundary x 10.13, VMEC ns = 50 | vacuum | 2 | 0 | +0.423 | +0.423 | 6.0 | 0.111 | 1.7e-4 | 1.7e-4 | 1.2e-3 | 8.2 | 0.91 | 0.51 |
| QHreac | vacuum | 4 | -4 | -1.238 | +2.763 | 8.0 | 0.166 | 1.0e-3 | 1.0e-3 | 2.3e-3 | 3.0 | 0.51 | 0.65 |
| QHb5 | beta 5% | 4 | -4 | -1.316 | +2.684 | 6.5 | 0.166 | 4.8e-3 | 4.7e-3 | 8.1e-3 | 11 | 1.8 | - |
| HSX | vacuum | 4 | +4 | +1.028 | -2.972 | 9.9 | 0.136 | 4.6e-2 | 4.6e-2 | 0.18 | 520 | 71 | 0.66 |
| NCSX | finite beta | 3 | 0 | +0.399 | +0.399 | 4.4 | 0.129 | 4.1e-3 | 4.1e-3 | 0.15 | 550 | 71 | (0.45) |
| LSP53 | vacuum (near-axis) | 3 | 0 | -0.299 | -0.299 | 9.9 | 0.108 | 3.0e-2 | 2.7e-2 | 9.3e-2 | 690 | 74 | - |
| QAasym | vacuum | 3 | 0 | -0.128 | -0.128 | 19.9 | 0.055 | 9.8e-3 | 7.5e-3 | 2.7e-2 | 2800 | 160 | - |
| LS54 | vacuum (near-axis, B2) | 4 | +4 | +1.144 | -2.856 | 73 | 0.020 | 1.4e-3 | 1.4e-3 | 1.4e-3 | 9800 | 190 | 0.62 |

**QAreac is not a separate design (Error 3).** Its boundary is the QAlp boundary scaled by 10.13 (the coefficients
agree to 3e-14 after scaling, `REVIEW.md`). Both are vacuum, fixed boundary, mpol = ntor = 8. Only ns (50 against 75)
and ftol differ. For this one field E differs by 1.45x at s = 0.01, about 3x at s = 0.25-0.5 and 3.4x at the edge
(3.6e-4 against 1.2e-3; `enb192.txt`). The Boozer-free E reproduces both files, so the spread is in the VMEC
solutions, not in the post-processing. **At the 1e-4 level the design-side E of precise QA is not converged in these
public files.** They are simsopt/DESC test files, not the published high-resolution equilibria. Landreman and Paul
report symmetry-breaking amplitudes of about 5e-5 B for precise QA (arXiv:2108.03711), consistent with QAlp's
rms_off of about 4e-5. The better-resolved QAlp (ns = 75) is the lower value and is used below. QAreac's ratio is
reported only as the resolution spread.

Reading (CLAIM, numerical). Against the M13 QA basin law extrapolated to the edge, (0.55-0.91) eps_B^4:

| design file | E_edge | E/eps^4 or E/eps^3 | ratio to the floor law (a lower bound on the gap) |
|---|---|---|---|
| QAlp (VMEC ns = 75) | 3.6e-4 | 2.38 | 2.6-4.3 |
| LPQA (DESC test boozmn) | 5.7e-4 | 4.49 | 4.9-8.2 |
| QAlp boundary at VMEC ns = 50 (QAreac file) | 1.2e-3 | 8.2 | 9-15 (resolution spread, not a design) |
| QHreac | 2.3e-3 | 0.51 (eps^3) | 1.3-1.5 against 0.35-0.38 eps^3 |

- Near the axis (s = .007-.05) precise QA is 10^2-10^4 x above the law. QAlp's E is about 1e-4 there, which is the
  design optimiser's level, not a near-axis law. This part is robust: M13's optimum shows that about a 1% field
  change removes the near-axis E of precise QA.
- Everything else in the table is 100-10^4 x above the respective laws.

What the ratios rest on (from `REVIEW.md`, "Robustness"; I agree with it):
1. One QA basin and one optimiser. Stall levels are uncertain by 10-20%, K = 400 point sources lowers them by 4-11%,
   and M13's linear-model floors are 5x lower. So the stall is an upper bound on the basin's infimum, possibly by up
   to about 5x.
2. Extrapolation in eps_B by 3.1-3.2x (about 100x in eps^4). No optimised QA data exist beyond eps_B = 0.034
   (rho_max = 0.3), while the design edge sits at rho of about 0.9-1. This is the largest single uncertainty: fifth-
   and higher-order terms could move the edge floor either way.
3. The design-side E carries a factor of 3 or more from equilibrium resolution (Error 3 above).
4. The same statistic at the same place: both sides are E at the outermost surface, and both profiles peak there.
5. QH is weak: the law comes from two unconverged runs at eps_B <= 0.070, while the design edge is at 0.166.
   Unconverged means the true QH stall is lower, so 1.3-1.5x is again only a lower bound on the gap.
6. Mirror units are robust.

**What is robust:** the upper bound on the floor is about 1e-4 in E at the precise-QA edge, roughly one order of
magnitude below the published precise designs, not four. **What is not:** the specific factors, and any statement
that the designs *sit at* the barrier.

## 2. Rigorous anatomy: what is explicit, what is not

### 2a. Sampling and remainder (ACCEPTED, disk version; `vander.py` -> `vander.txt`, exact sympy for rational nodes; referee's own numbers `review/vander_ref.txt`)
Setting: a smooth regular Cartesian Boozer disk (filled core), as in 365e972e. This is not the isolated-tori setting
of cb049dac, whose sampling goes through the trace fit and limiting ellipses; those steps were not made explicit.
Write U = K(1/b)/||1/b|| = sum_j r^j U_j + R_5, where U_j only carries Fourier modes |m| <= j with m = j mod 2. On
r_i = a sqrt(t_i), Parseval in (theta, phi) gives, block by block in m,
`sum_i ||U_<=4(r_i)||^2 >= lambda_m(t) sum_j a^(2j) |u_jm|^2`, where lambda_m is the smallest eigenvalue of
V_m^T V_m and (V_m)_ij = t_i^(j/2) for j in {|m|, |m|+2, .., 4}. Hence
`max_i E(r_i) >= sqrt(lambda_*(t)/3) (a/L)^4 Gamma_L - M5 a^5`, with `Gamma_L^2 = sum_{j<=4} L^(2j) ||U_j||^2` and
a <= L.

M5 bounds the fifth radial derivative of U on the tube. It is explicit given C^5 bounds on the field near the axis,
i.e. relative to assumed Boozer-disk data; these bounds are not derived from cb049dac's data (L+-, d, b+-).

| nodes t | lambda_* | c_samp = sqrt(lambda_*/3) |
|---|---|---|
| (1/3, 2/3, 1) | 2.79e-3 | 0.0305 |
| (1/4, 1/2, 1) | 3.62e-3 | 0.0347 |
| (1/10, 2/5, 1) | 8.78e-3 | 0.0541 |
| (1/9, 1/2, 1) | 1.066e-2 | 0.0596 |
| optimum, t -> (0, 0.52, 1) (axis + two, as in cb049dac) | 2.036e-2 | 0.0824 |

The m = 0 block (j = 0, 2, 4) always limits. The m = 3 and m = 4 blocks have lambda >= 1.

### 2b. The first-order transform identity (ACCEPTED, proved at first order; `sigma_sym.py` -> `sigma_sym.txt`, exact; referee's re-derivation `review/sigma_flow.txt`)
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

The referee re-derived the same equation independently from linear field-line kinematics (A' + u'AJ^T = MA for the
transverse linear flow, with the free strain eliminated; in vacuum the vorticity is torsion only). With an axial
current, tau -> tau - mu0 J/(2 B0).

Consequences (ACCEPTED, elementary):
- **(T1) Torsion budget.** `|iota0 - N| <= T*_w + ||chi'||_inf`, with `T*_w = oint |tau| w dl / oint w dphi_B`.
  This uses W >= 2w. QS through degree 1 (chi' = 0, B0 constant) gives `iota0 - N = -2 oint tau kappa^-2 dl /
  oint kappa^-2 (e+1/e) dphi_B`, hence |w0| <= T*. Equality holds iff the sections are round and tau has one sign.
  A planar axis (tau = 0) that is QS through degree 1 has iota0 = N.
- **(T2) Explicit first-order barrier on low-torsion axes.** Let beta = B1/B0^2 be the complex amplitude of the
  first harmonic. Then |chi'| <= |beta'|/|beta|. The degree-1 part of U is the m = +-1 mode
  -Re[beta' e^(i(theta - N phi_B))]/||1/B0||, which is orthogonal to the m = 0 and m = 2 parts. If
  `T*_w <= (1 - q)|w0|` with 0 < q <= 1, then (T) and Cauchy-Schwarz give
  `<|beta'|^2>^(1/2) >= q |w0| min|beta| (min W / max W)`, so on ONE torus of Boozer radius r
  `E(r) >= (q |w0| / sqrt 2) (min|beta| / <B0^-2>^(1/2)) (min W / max W) r - M3 r^3`.
  Every constant is a first-order datum of the field, apart from M3, which is a C^3 bound. Scope: by (T1) this never
  applies to a field that is QS through degree 1, and every design in `identity.txt` has T* of about 1.5-2 |w0|. It is a
  statement about torsion-poor axes.
- **(T3) Closure lemma (explicit).** Take a closed C^3 curve of length L with |kappa - kappa_m| <= eps,
  |tau - tau_m| <= eps and **kappa_m > eps** (so that the Frenet frame exists). Then `|tau_m| <= eps omega L / sqrt 2`,
  where omega = sqrt(kappa_m^2 + tau_m^2). Proof sketch: the frame defect obeys |Delta e| <= sqrt2 eps s, because the
  propagators are orthogonal and the Frenet-type skew matrix of the difference has operator norm
  sqrt(dkappa^2 + dtau^2). The tangent of the constant-(kappa, tau) helix has constant component tau_m/omega along
  the Darboux axis, and closure needs oint t ds = 0.

Where the nonconstructive constant lives. The chain behind P5 is:

> E = o(r^4) => constant (kappa, tau, tilt) => closed curve, so a circle => tau = 0 => (T1) w0 = 0, a contradiction.

The quantitative version of this chain needs four steps:

| step | statement | status |
|---|---|---|
| Q1 | degree 0..4 residual <= eps_res => \|kappa - kappa_m\|, \|tau - tau_m\| <= C_P5 eps_res^alpha | OPEN: the stability of the P5 classification; it may be Hoelder (alpha < 1) rather than linear |
| Q2 | closure gives a small mean torsion | explicit: T3 (kappa_m > eps) |
| Q3 | T*_w <= max(G0/B0) (\|tau_m\| + eps), where G0/B0 = L/2pi when B0 is constant | explicit |
| Q4 | (T2) gives a first-order contradiction once T*_w < \|w0\| | explicit |

Everything outside Q1 is explicit. So, **given explicit class bounds** (kappa_min, an elongation bound, min |B1|,
the C^5 norms of the disk), **an explicit C1 reduces to an explicit stability constant for the vacuum P5
classification** (accepted in outline as a sufficiency reduction in the disk class; only sufficiency is shown).
a0 is not made explicit by this chain. Axes with a torsion deficit already have an explicit, and much stronger,
first-order bound (T2).

Literature (one standard web search plus one abstract fetch):
- The non-QS first-order equation is the sigma equation of the omnigenous / QI near-axis construction. Plunk,
  Landreman & Helander (JPP 2019) and Camacho Mata, Plunk & Jorge (JPP 2022, arXiv:2206.08417) write it as
  `sigma' + (iota - alpha')(sigma^2 + 1 + B0^2 dbar^4/4) - G0 dbar^2 (tau + I2/2) = 0`, with alpha' corresponding
  to N - chi' and a different normalisation of dbar.
- So (T) is the period integral of a known equation. Mercier's on-axis formula (torsion, rotating elongation,
  current) is the classical related result.
- The search found no explicit statement of the budget (T1), the elongation form W = w (e + 1/e), or (T2). Their
  novelty is not established either way.

### 2c. Numerical check of (T) on public axes (`identity.py` -> `identity.txt`; rerun byte-identical by the referee)
Inputs:
- Axis kappa and tau from the wout m = 0 modes.
- e(phi) from the m = 1 modes of a small-s surface, mapped to the normal plane (projection along the tangent).
- w from the m = 1 Nyquist |B| modes, or the QS weight kappa^-2.
- The Boozer measure dphi_B = (B0/G0) dl.

The identity's orientation is opposite to VMEC's (Z -> -Z), so the target is -iota0_VMEC - N'.

| config | target | (A) sigma-eq., etabar from b1 slope | (B) (T) with measured e, w = \|B1\|^2/kappa^2B0 | T* | \|w0\|/T* | 2/<e+1/e>_w | <e>_w |
|---|---|---|---|---|---|---|---|
| QAlp | -0.4232 | -0.4226 (0.1%) | -0.4228 (0.1%) | 0.831 | 0.51 | 0.67 | 2.6 |
| QAreac (same boundary as QAlp) | -0.4230 | -0.4226 (0.1%) | -0.4227 (0.1%) | 0.831 | 0.51 | 0.67 | 2.6 |
| QHreac | -2.7625 | -2.7580 (0.2%) | -2.7619 (0.0%) | 4.28 | 0.65 | 0.65 | 2.7 |
| LS54 | +2.8561 | +2.8554 (0.0%) | +2.8566 (0.0%) | 4.60 | 0.62 | 0.62 | 2.9 |
| HSX | +2.9707 | +2.9169 (1.8%) | +3.0602 (3.0%) | 4.50 | 0.66 | 0.68 | 2.6 |
| NCSX (finite beta, outside hypotheses) | -0.3463 | -0.3854 (11%) | -0.2941 (15%) | 0.77 | 0.45 | 0.70 | 2.3 |

How to read the table:
- **Precise vacuum QS designs.** (T) holds to <= 0.5% on three distinct designs (QAlp/QAreac are one boundary).
  Dropping chi' is accurate there.
- **HSX (not precisely QS).** The 2-3% errors are consistent with the dropped chi' term, but this was not verified.
  HSX's first |B| harmonic is not phase-locked to the Boozer theta.
- **Single-signed torsion (QH, LS54, HSX).** |w0|/T* equals 2/<e + 1/e>_w, as (T) requires.
- **QA.** A further 24% of T* is lost to sign changes of the axis torsion (signed/unsigned weighted torsion = 0.76).
- **Superseded scripts.** `torsion.py` and `elong.py` integrated in the cylindrical angle, giving errors of 2-10%.
  The correct Boozer measure is needed for sub-percent agreement.

## 3. Parameter dependence

**(a) Where C1 can degenerate (ACCEPTED, nonconstructive).** Same compactness setting as X166, in the compact
Boozer-disk class: Gamma >= f(d_circ) with f > 0 for d_circ > 0. Here d_circ is the C^3 distance of the axis from
planar circles. Proof:
- If Gamma -> 0 along a sequence, a limit has E = o(r^4).
- In vacuum, w0 != 0 is impossible for such a limit [365e972e]. So w0 = 0, and E = o(r^3) then forces a circular axis.

So C1 degenerates only where the axis tends to a planar circle. Approaching it also forces T* -> 0 and, by (T1),
w0 -> 0 unless the degree-1 residual grows.

**(b) The w0 -> 0 limit depends on the helicity (ACCEPTED, from 365e972e).**
- At w0 = 0, E = o(r^3) forces a circle AND N = 0. So for N != 0 the jets of degree <= 3 cannot all vanish at
  w0 = 0, and by compactness Gamma stays bounded below as w0 -> 0. C1 does not vanish there, and near w0 = 0 the
  obstruction is even third order.
- The brief's "C1 must vanish as w0 -> 0" holds on the N = 0 (QA) branch only. There, the circular zero-transform
  examples with arbitrarily late breaking force C1 -> 0.

**(c) Rate on the QA branch (CLAIM: exact ingredients, not re-derived by the referee; heuristic rate).**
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
  omega and cannot help. Transform needs the two in quadrature (cross term nonzero). So **near the circle, no
  first-order perturbation that is QS through degree 2 carries O(delta^2) transform.** The cheapest
  transform-carrying perturbations break QS at degree 2 (the breathing part) and at degree 3 (the wobble).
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
  **Gamma_min = c(e_max) sqrt|w0|**, with c = 0.79 for round sections and 0.53 at the design-like elongation 2.7.
- Heuristic consequences:
  - The sampling constant behaves as C1(w0) = c_samp Gamma_min, i.e. about (0.03-0.08) x (0.5-0.8) sqrt|w0| R^-4
    for elongation <= 2.7, on the QA branch. This is the sqrt|w0| law.
  - At a fixed small radius a, balancing the degree-2 and degree-3 costs gives inf E(a) ~ sqrt|w0| a^(5/2) over
    near-circle fields. Near the circle the true obstruction is therefore much stronger than a^4.

Caveats:
- The Gamma_min numbers ignore surface-shape corrections above the lowest nonzero degree and degree 4. They are not a
  rigorous bound.
- Fields that are QS through degree 3 with w0 != 0 do not exist perturbatively near grad(phi). So the a0 -> 0 constant
  (inf ||U_4|| at QS through degree 3) is NOT governed by this regime. Its w0 dependence is open.
- Two steps are heuristic: extending the kernel to all circular limit fields, and the claim that minimisers approach
  them.

**(d) Trace exclusions.**
- ACCEPTED for the disk class: the vacuum jet theorem has d = 4 for every w0 != 0, with no resonance exclusion. The
  exclusion m w0 in Z for m = 1, 2, 3 applies only with p'(0) != 0. So Gamma > 0 at iota0 = 1/2 and +-1/3, and the
  compactness constant is uniform across them. The Boozer-disk sampling of 2a has no trace hypothesis at all.
- Accepted in cb049dac: trace -1 is already admitted by the ten weak area moments. Trace -2 (linear return -I, every
  ellipse invariant) is a conditioning artefact of the return-map route, which still carries the trace hypothesis
  (CLAIM for the isolated-tori version).
- Trace +2 mixes w0 -> 0, which is genuine on the QA branch only, with iota0 in Z \ {0}, where in vacuum C1 > 0.
- Heuristic (CLAIM): near low-order resonances the regular near-axis tori can disappear. At iota0 = 1/3 a nonzero
  resonant cubic term makes the axis unstable, so the onset radius a0 shrinks, roughly a0 <~ |iota0 - 1/3|/|c3|. The
  jet gap does not.

**(e) Other parameters (CLAIM, numerical).** In the QA basin the floor law is c eps_B^4 with c = 0.55-0.91, and
eps_B = etabar a = (etabar R)/A. So:
- Aspect ratio enters as A^-4.
- etabar R enters as its fourth power. etabar R is 0.63-0.67 for precise QA and about 1.3 for the QH and HSX
  designs; it grows with nfp and helicity.
- Helicity may change the order: the two unconverged QH runs give E = 0.35-0.38 eps_B^3.
- w0 enters through (c) and through the torsion budget (T1).

**(f) Reconciliation with the P2 floor 0.10 eps^2 (brief item; CLAIM, my reading of `swarm/P2/near_axis2.md` §4,
not checked by the referee).** P2's fourth-order floor does not contradict a uniform positive C1, for three
independent reasons:
- The family leaves the vacuum class. p'(0) = 0.143 is frozen, the seed is a current-carrying axisymmetric solution
  (`near_axis.md`: p'(0) = 0.3, I2 = 0.2), and I2 is one of the free unknowns. With p'(0) != 0 the jet theorem itself
  carries resonance exclusions.
- The family's eps -> 0 limit is exactly QS. The floor vanishes as eps -> 0 because the limit is an axisymmetric
  torus with current-driven transform (iota0 = 0.216 + 14.6 eps^2, extrapolated to 0.216 at eps = 0). In vacuum the
  corresponding limit is the planar circle with w0 -> 0 on the N = 0 branch, which is exactly where C1 is allowed to
  degenerate (3a, 3b). A uniform C1 is claimed only on compact vacuum classes that stay away from it.
- The statistics differ. P2 reports the least-squares residual of the truncated near-axis equations (rms over toroidal
  harmonics at fixed axis mode eps), not E on tori, and eps is an axis non-circularity, not eps_B.

What stays open: whether a vacuum analogue of P2's family has a floor that also vanishes like eps^2 (consistent with
3a only if the axis approaches a circle) or like the heuristic sqrt|w0| of (c). No quantitative comparison of the two
coefficients was attempted.

## 4. The true constant, numerically
- **No independent near-axis minimisation was done.** No fourth-order vacuum near-axis code was available, and an
  M13-type continuation, which needs about 4 cores, 6 GB and 2-4 h per stall, did not fit the budget.
- **Upper bound (CLAIM, numerical, from one basin).** For three tori inside M13's optimised region,
  max_i E_i <= (0.66-0.91) eps_B^4, with eps_B at the outer torus. So the true constant in mirror units is
  <= 0.66-0.91 at nfp 2, iota0 = 0.42. In the brief's units (a = effective radius) that is C1 <= (0.66-0.91) etabar^4,
  i.e. 0.13-0.18 R^-4 for precise QA's etabar R = 0.665. The stall may exceed the basin infimum by up to about 5x
  (M13's linear-model floors).
- **Lower bound (proved, nonconstructive).** C1 > 0. On the disk, C1 >= c_samp Gamma_min L^-4 - M5 a0, with
  Gamma_min unknown (Q1).

M13's "3e-5 rho^4" and E are different statistics: E/rms = 5-6 for these spectra. So the brief's comparison has to go
through `m13_E.txt`, not through the bare coefficient.

## 5. Design consequences (CLAIM / heuristic, as marked)
- **CLAIM (numerical): the barrier is not shown to be negligible for present designs.** The M13 data, read in
  consistent units, bound the QA floor at the precise-QA edge above by about 0.7-1.4e-4. So they no longer suggest a
  floor four orders below the designs. The designs' edge E is 2.6-8x (precise QA) and 1.3-1.5x (precise QH, against
  unconverged runs) above these upper bounds. These factors are lower bounds on the gap, not measurements of it.
  - Read as a cap on improvement: **if** M13's stall is the infimum of its basin **and** the eps_B^4 law extends from
    eps_B = 0.034 to 0.11, precise QA could lower its edge E by at most about 2.6-8x within its basin.
  - Nothing shows that the true floor is that close. Its only lower bound is the nonconstructive C1 > 0.
  - The design-side E itself is uncertain by a factor of about 3 from equilibrium resolution (Error 3).
- **CLAIM (numerical): aspect ratio.** A precise QA at A = 4 with the same etabar R would have an extrapolated floor
  (0.55-0.91)(0.665/4)^4 = 4.2-6.9e-4, about today's precise-QA edge E (3.6-5.7e-4). Same caveats.
- **Numerical: precise QA's error is not a fourth-order profile.**
  - QAlp is roughly flat: E = 1.2e-4 at s = .007, 1.4e-4 at .25, 1.9e-4 at .49, 3.6e-4 at the edge
    (`design.txt`, `enb192.txt`).
  - LPQA has its minimum, 2e-5, at s = .39, which is its target surface.

  So the inner region is far above the floor law (10^2-10^4 x), and a radially weighted objective could lower it
  there. This part does not depend on the extrapolation.
- **Exact identity, numerical values (ACCEPTED): the transform costs torsion.** With QS through degree 1,
  iota0 - N = -2 oint tau kappa^-2 dl / oint kappa^-2 (e + 1/e) dphi_B. Elongation 2.6-2.9 costs about 1/3 of the
  torsion budget, and QA loses another 1/4 to torsion sign changes. Rounder sections, or coherent torsion, give the
  same w0 with less torsion.
- **Heuristic: the barrier constant should depend on the torsion budget.** By 3(a), the barrier's existence is tied
  to the non-circularity of the axis. That suggests C1 is best parametrised by T* (or d_circ) rather than by w0. This
  is a hypothesis for a w0- and T*-scan of M13-type floors.

## 6. What failed, and its scope
- Version 1's design numbers: double normalisation of M13's amplitudes (Error 1), the QH H1 radius mismatch
  (Error 2), QAreac counted as a separate design (Error 3) and the direction of the bound (Error 4). Fixed here; the
  corrected numbers reproduce the referee's.
- The near-circle prefactor is only crude: 0.79 for round and 0.53 for elongation-2.7 surfaces. Surface-shape
  corrections beyond the lowest nonzero degree, and degree 4, are not included. `omega.py` and `omega2.py` lacked
  the axis-closure term: their trace was nonzero and their omega is wrong. They are superseded by
  `omega3.py`/`omega4.py`.
- Q1 (quantitative P5 stability) was not attempted beyond isolating it.
- No near-axis minimisation of the true constant (section 4).
- `torsion.py` and `elong.py` used the cylindrical measure. They are superseded by `identity.py`.
- Intermittent tool-permission denials cost a few minutes in both sessions. No data were affected.

## 7. Unfinished runs
None. Every script listed below finished, and its output file is complete.

## 8. Open problems and ideas not pursued
1. **Q1, the stability of the vacuum P5 classification.** Linearise the degree-2..4 rows about the
   constant-geometry solutions (the kinematic form of (T) isolates where torsion enters) and combine the result with
   T3 and T2. Expect a Hoelder exponent if the linearisation is degenerate.
2. **An exact near-circle prefactor.** Extend `omega5.py` with the surface shapes beyond the linear ellipse and include
   degree 4 in Gamma.
3. **Outward continuation of the M13 QA basin to rho_max = 0.5-0.9.** It is the only test of the extrapolation the
   design reading rests on (about 4 cores, 6 GB, 2-4 h per stall).
4. **Design-side convergence.** E(s) on the published high-resolution precise QA/QH equilibria, or VMEC/DESC reruns
   at ns >= 150, mpol, ntor >= 12, evaluated with the Boozer-free route of `review/e_noboozer.py`.
5. **Converged QH stalls**, to settle third versus fourth order for QH and the coefficient. The jet theorem does not
   explain a third-order QH floor at w0 = 2.76.
6. **A w0-scan of M13-type QA floors** (iota0 = 0.2, 0.3, 0.42, 0.6), also recording T*.
7. **A vacuum analogue of P2's family** (section 3f), to compare its floor rate with 3(c).
8. **Full novelty check of (T1)/(T2).**

## 9. Proposed text for 358b7994 (proposal only; the graph is not edited)
Proposed addition to the node's note (CLAIM, numerical; numbers from `m13_E.txt`/`table.txt`, matching the referee's
`review/m13_E_ref.txt`):

> Units and statistic. rho is in units of Delta, the outboard axis-to-boundary distance at phi = 0 of the DESC
> precise QA (Delta = 0.0854 R0; field lines start at p + rho Delta). It is not a/R. The floor values are
> M13's F = sqrt(sum over the six lines of (rms of the non-symmetric |B| / B00)^2). In the two-term residual
> E = ||K(1/|B|)||/||1/|B|||, K = N d_theta + d_phi (365e972e, cb049dac), measured on the outermost optimised line,
> the stalls are E = 3.7e-10, 5.2e-9, 6.9e-8, 9.2e-7 at rho_max = .0375, .075, .15, .3, i.e. E/rho^4 = 1.1-1.8e-4,
> and in mirror units E = (0.66-0.91) eps_B^4 with eps_B = |b_10|/B00 = 0.0045-0.034 at that line (local exponent
> 3.85; E/rms = 5-6). Precise QA's slope gives rho = (0.88-0.97) sqrt(s). Extrapolated to the precise-QA edge
> (eps_B = 0.106-0.111) the law gives E of about 0.7-1.4e-4, an upper bound on the basin floor there (the stall may
> exceed the basin infimum; the extrapolation covers a factor 3 in eps_B). The QH runs (not converged) give
> E = 0.35-0.38 eps_B^3 at eps_B = 0.020-0.070. [numerical, CLAIM; M291 version 2, corrected after its referee;
> swarm/M291/m13_E.txt, swarm/M291/table.txt, swarm/M291/review/m13_E_ref.txt]

## Files (all in swarm/M291/)
- `geom.py`/`geom.txt`: units.
- `m13_E.py`/`m13_E.txt`: M13 spectra converted to E (version 2: amplitudes as stored).
- `design.py`/`design.txt` and `table.py`/`table.txt`: design table (version 2: Part A amplitudes as stored; E and
  eps_B on the same outermost line).
- `enb192.txt`: my run of the referee's Boozer-free `review/e_noboozer.py` on the three wout files at 192 x 192.
- `vander.py`/`vander.txt`: sampling constants.
- `circle.py`/`circle.txt`: near-circle kernel.
- `omega3.py`/`omega3.txt` and `omega4.py`/`omega4.txt`: near-circle O(delta^2) transform form and its cost. They
  supersede `omega.py`/`omega.txt` and `omega2.py`/`omega2.txt`.
- `omega_check.py`/`omega_check.txt`: field-line integration check of G_tot.
- `omega5.py`/`omega5.txt`: prefactor on elliptical near-axis surfaces.
- `sigma_sym.py`/`sigma_sym.txt`: identity (T), exact.
- `identity.py`/`identity.txt`: (T) on design axes. It supersedes `torsion.py`/`torsion.txt` and
  `elong.py`/`elong.txt`.
- `result_1.md`: version 1 (superseded design numbers). `REVIEW.md`, `review/`: the referee's report and scripts.
- `NOTES.md`: log.
