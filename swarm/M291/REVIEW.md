# M291 review: explicit pieces, parameter dependence and design reading of the fourth-order vacuum barrier

Referee: Claude Opus 5.5, 20 Dec 2026, cores 12–13. I read BRIEF.md, BRIEF_NOTES.md, NOTES.md, result.md and the
scripts behind each result, and I checked M13's spectra and their writer (`swarm/M13/spec3.py`). My own scripts and
outputs are in `swarm/M291/review/` (not committed):

- `e_noboozer.py` → `e_noboozer.txt`: E computed from wout data **without a Boozer transform**. It uses
  the two derivative identities B·∇f = (B²/D)(ι f_θ + f_φ) and B×∇ψ·∇f = (B²/D)(G f_θ − I f_φ), evaluated in VMEC
  coordinates, with the Boozer area weight |√g| B². About 5 s per file.
- `e_boozmn.py` → `e_boozmn.txt`: E on boozmn surfaces, by direct sums.
- `m13_E_ref.py` → `m13_E_ref.txt`: M13 spectra converted to E, using the amplitudes as stored (under 1 s).
- `vander_ref.py` → `vander_ref.txt`: the sampling constants, with an exact m = 0 Gram matrix and a grid optimum
  (about 10 s).
- `sigma_flow.py` → `sigma_flow.txt`: an independent re-derivation of the identity (T) from linear field-line
  kinematics (2 s).
- `identity_rerun.txt`: `swarm/M291/identity.py` rerun (6 s). It is byte-identical to `identity.txt`.

All runs went through `SW_MEM_GB≤2 swarm/sw run M291 …`.

## Verdicts

| # | Result (hypotheses, scope) | Grade | Evidence | What is missing |
|---|---|---|---|---|
| 1 | **Units of M13's floor.** M13's ρ is measured in units of Δ, the outboard axis–boundary distance at φ = 0 (0.0854 R for the DESC precise QA). It is not a/R. In E the floor is about 1e-4 at the precise-QA edge, not about 1e-8 as BRIEF_NOTES had it. | **ACCEPTED**, numerical reading | `swarm/M13/result.md` (Method) and `spec3.py` l.24, 45: lines start at `p + r·DEL`. Own conversion in `m13_E_ref.txt`. | Corrected coefficient: see Error 1. With it the edge floor is 0.7–1.4e-4. The headline stands. |
| 2 | **Design reading.** Precise QA at its edge sits 3.4–9× above the extrapolated QA basin floor (0.5–0.7 ε_B⁴). Precise QH sits 2.5× above the QH basin law (0.2 ε_B³). | **CLAIM** (numerical). **The numbers need correcting** (Errors 1–3). | Design-side E reproduced to 3 digits by an independent, Boozer-free route (`e_noboozer.txt`, `e_boozmn.txt`). | Corrected: precise QA **2.6–8×** (QAlp, LPQA). The same boundary in the ns = 50 file gives 9–15×. Precise QH: **1.2–1.5×** above the law of the *unconverged* QH runs. For what these numbers rest on, see "Robustness". |
| 3 | **Identity (T).** Hypotheses: smooth vacuum field; elliptic closed axis with κ > 0; first-order Boozer jet; first \|B\| harmonic nonzero. Statement: (ι₀ − N)∮W dφ_B = −2∮τ w dl − ∮χ′W dφ_B, with W = w(e + 1/e) = g⁴/c² + 1 + σ², for any integer N. | **ACCEPTED** (proved at first order) | Lane: exact sympy from the vacuum Boozer relations (`sigma_sym.txt`). **Referee: independent re-derivation** (`sigma_flow.py`): the same equation follows from A′ + u′AJᵀ = MA for the transverse linear flow M = l′(S + τJ) + ½tr M·I once the free strain S is eliminated. In vacuum the vorticity is torsion only. Numerically, (T) with the measured e and w reproduces VMEC's ι₀ to ≤ 0.5% on QAlp, QAreac, QHreac and LS54 (`identity_rerun.txt`). VMEC computes ι₀ independently of (T). | Nothing for the stated scope. With an axial current, τ → τ − μ₀J/(2B₀) (the I₂ term). Novelty: (T) is the period integral of the known omnigenous σ-equation (Plunk–Landreman–Helander 2019). The elongation form, (T1) and (T2) were not found in a quick search. |
| 4 | **(T1) Torsion budget**, \|ι₀ − N\| ≤ T*_w + ‖χ′‖∞. With QS through degree 1 this gives \|w₀\| ≤ T*, with equality iff the sections are round and τ has one sign. A planar axis that is QS through degree 1 has ι₀ = N. | **ACCEPTED** | Follows from (T) and W ≥ 2w. Checked line by line. The design values \|w₀\|/T* = 0.51–0.66 reproduce. | — |
| 5 | **(T2) Explicit first-order barrier** when T*_w ≤ (1−q)\|w₀\|: E(r) ≥ (q\|w₀\|/√2)(min\|β\|/⟨B₀⁻²⟩^½)(min W/max W) r − M₃r³. | **ACCEPTED** | Checked: (T) gives \|∮χ′W\| ≥ q\|w₀\|∮W. Cauchy–Schwarz gives ⟨χ′²⟩^½ ≥ q\|w₀\| min W/max W. Then \|β̃′\| ≥ \|β\|\|χ′\|. The m = ±1 content starts at degree 1, the next is degree 3. | Scope: by (T1) it **never applies to a field that is QS through degree 1**. Every design has T* ≈ 1.5–2\|w₀\|. It is a statement about torsion-poor axes. |
| 6 | **(T3) Closure lemma.** A closed C³ curve with \|κ−κ_m\|, \|τ−τ_m\| ≤ ε has \|τ_m\| ≤ εωL/√2. | **ACCEPTED** | Re-derived. The frame defect obeys \|Δe\| ≤ ‖A−A₀‖_op s ≤ √2εs, because the propagator is orthogonal and the Frenet-type skew matrix has operator norm √(δκ² + δτ²). Then project ∮t = 0 on the helix's Darboux axis. | Add the hypothesis κ_m > ε, so that the Frenet frame exists. |
| 7 | **Sampling constant.** On a smooth regular Cartesian Boozer disk (filled core): max_i E(r_i) ≥ √(λ*/3)(a/L)⁴Γ_L − M₅a⁵. c_samp = 0.0305 for t = (1/3, 2/3, 1), 0.0596 for (1/9, 1/2, 1), and 0.0824 at the optimum t = (0, 0.52, 1). | **ACCEPTED** (disk version) | Proof checked. The parity and degree structure of the Cartesian Taylor jet is correct, and the r-dependent normalisation ‖1/b‖ is even in r. Own numbers in `vander_ref.txt`: exact m = 0 eigenvalues 2.792774e-3, 3.615768e-3, 1.066203e-2, 8.781680e-3. Grid optimum λ* = 2.0358e-2 at (0, 0.52). The m = 0 block always limits. | It is **not** the isolated-tori statement of cb049dac: that one needs no filling, and its sampling goes through the trace fit and limiting ellipses, which were not made explicit. "Explicit given C⁵ bounds" means relative to assumed Boozer-disk data (disk radius, C⁵ norms). These are not derived from (L±, d, b±). |
| 8 | **Reduction.** An explicit C₁ follows from an explicit stability constant of the vacuum P5 classification (Q1), via T3, Q3 and T2. | **accepted in outline**, as a sufficiency reduction in the disk class | The chain closes: small Γ ⇒ (Q1) nearly constant κ, τ ⇒ (T3) small τ_m ⇒ (Q3) small T*_w ⇒ (T2) Γ bounded below. That contradicts small Γ. | "Equivalent" is an overstatement (Error 5): only sufficiency is shown. The chain also needs explicit class bounds on κ_min, elongation, min\|B₁\| and C⁵ norms. a₀ is not explicit. Q1 may be Hölder (Łojasiewicz) rather than linear. |
| 9 | **(3a) Γ degenerates only near planar circles.** In the compact disk class, Γ ≥ f(d_circ) > 0. | **ACCEPTED** (nonconstructive) | A compactness consequence of 365e972e. A limit with Γ = 0 has E = o(r⁴). In vacuum w₀ ≠ 0 is then impossible, and w₀ = 0 forces a circle. | — |
| 10 | **(3b)** As w₀ → 0, C₁ → 0 only on the N = 0 branch. For N ≠ 0 a degree-3 gap survives. | **ACCEPTED** (nonconstructive) | 365e972e: at w₀ = 0, E = o(r³) forces a circle and N = 0. The late-breaking examples are N = 0. | — |
| 11 | **(3c) Near-circle rate**: Γ_min = c(e)√\|w₀\|, with c = 0.79 (round) and 0.53 (e = 2.7). So C₁ ~ \|w₀\|^½. | **heuristic** on exact ingredients. The ω-form is a **CLAIM**. | Not re-derived by me. The lane cross-checked G_tot for n = 2 by field-line integration (`omega_check.txt`), and the rotating ellipse gives 4δ²/n. The √\|w₀\| scaling is consistent with "transform O(δ²), residual O(δ)". | An exact computation that includes degree 4 and the surface-shape corrections (lane's §8.2). |
| 12 | **(3d) Trace exclusions are artefacts.** In vacuum, Γ > 0 at ι₀ = ½ and ±⅓, and at ι₀ ∈ ℤ∖{0}. Only a₀ shrinks near resonances. | **ACCEPTED for the disk class**: the vacuum jet theorem has d = 4 for every w₀ ≠ 0. **CLAIM/heuristic** for cb049dac's isolated tori and for the a₀ statement. | 365e972e table. | The return-map route of cb049dac still carries the trace hypothesis. |
| 13 | **(3e)/§5 Levers**: floor ∝ (η̄R/A)⁴. A = 4 at precise-QA η̄R reaches today's edge error. QH basins are third order. | **CLAIM** (numerical, one basin each). "Third order" for QH is **tentative**: both runs are unconverged (M13). | Arithmetic checked. With the corrected coefficient, A = 4 gives 4.2–7.0e-4, against 3.6–5.7e-4 today. | Converged QH stalls. |
| 14 | **§4** Upper bound on the true constant from M13: C₁ ≤ 0.6 η̄⁴ ≈ 0.1 R⁻⁴. | **CLAIM** (numerical) | — | Corrected: C₁ ≤ (0.66–0.91) η̄⁴ ≈ 0.13–0.18 R⁻⁴ for precise QA's η̄R = 0.665. No lower estimate was attempted (brief item 3). |

## Errors and overstatements

1. **Double normalisation of M13's amplitudes.** `swarm/M291/m13_E.py` l.28, 31, 38 and `swarm/M291/design.py` l.42, 45
   (Part A) compute `b = c / B00`. But `swarm/M13/spec3.py` l.87 already stores `cosd = v / b00`, and the row's `B00` is
   b00 itself (0.907 for QA, 0.797 for QH). So E and ε_B on the M13 side are both inflated by 1/B00 = 1.103 (QA) and
   1.255 (QH). The flawed numbers and their corrections, from `m13_E_ref.txt`:
   - Mirror-unit coefficients E/ε⁴ are understated by 1.34 for QA. Correct values: 0.66 (B2, ε = 0.034), 0.72,
     0.83, 0.91 (W0375).
   - E/ε³ is understated by 1.57 for QH.
   - E/ρ⁴ is overstated by 1.10: 1.14–1.85e-4, not 1.26–2.04e-4.
   - The ρ ↔ √s calibration is ρ = (0.88–0.97)√s, not (0.81–0.85)√s. This also removes most of the mismatch with
     ρ = 1 on the outboard boundary.
   - The derived laws in flux units, effective radius and outboard distance (result.md §1) shift by the same
     factors.
2. **QH H1 radius mismatch.** In result.md §1, row "QH H1", and in `table.py` l.17–19, E is taken on the outermost
   line inside ρ_max, which is ρ = 0.45. ε_B is scaled to ρ_max = 0.5. Correct values (with 1): ε_B = 0.0702,
   E/ε³ = 0.383, not 0.098 and 0.18. QW125 has a line at ρ_max, and its corrected E/ε³ is 0.346. **The QH law is
   0.35–0.38 ε_B³, not 0.2.**
3. **QAreac is not a separate design.** result.md §1 ("The QA reactor is 12–16x above it") treats it as one. Its
   boundary is the QAlp boundary scaled by 10.13, and the coefficients agree to 3e-14 after scaling. Both files are
   vacuum, fixed boundary, mpol = ntor = 8. Only ns differs (50 against 75) and ftol. For this one field E differs by
   1.45× at s = 0.01, 3× at s = 0.25–0.5 and 3.4× at the edge (3.6e-4 against 1.24e-3).
   - My Boozer-free E reproduces both files to 3 digits, so the post-processing is not the cause: the spread is in
     the VMEC solutions.
   - **At the 1e-4 level, the design-side E of precise QA is not converged in the public files.** These are
     simsopt/DESC *test* files (`swarm/M182/scratch/public/inputs.txt`), not the published high-resolution
     equilibria.
   - Landreman–Paul report symmetry-breaking mode amplitudes of about 5e-5 B for precise QA
     ([arXiv:2108.03711](https://arxiv.org/abs/2108.03711), abstract). That is consistent with QAlp's
     rms_off ≈ 4e-5.
4. **The design reading flips the direction of the bound.** Summary 1 and §5 say "the barrier is not negligible for
   present designs" and "within 2.5–9x of the extrapolated basin floors". But M13's stalls are achieved values, so
   they are upper bounds on the floor; the lane says so itself in §1 Caveats and §4. Comparing designs with them
   gives a **lower bound on the gap** between the designs and the true floor. Correct statement:
   - The M13 data, read in consistent units, no longer suggest a floor four orders below the designs.
   - Extrapolated, they bound the floor above by about 1e-4 at the precise-QA edge.
   - If M13's stall is the basin's infimum, precise QA cannot lower its edge E by more than about 2.6–8× without
     leaving its basin.
   - Nothing yet shows that the true floor is that close. Its only lower bound is the nonconstructive C₁ > 0.
5. **"An explicit C₁ is equivalent to an explicit stability constant for P5"** (result.md §2b) should read "reduces
   to, given explicit class bounds" (Verdict 8).
6. **Summary item 3 does not state the scope** of the explicit pieces: a smooth regular Boozer disk (filled core),
   not cb049dac's isolated tori.
7. **Brief item not addressed.** BRIEF.md asked to reconcile the P2 floor of 0.10 ε² with a uniform positive C₁. The
   result does not mention it.

## Robustness of the design numbers (what they rest on)

The corrected numbers. The precise-QA edge floor is c·ε_B⁴, with c between 0.55 and 0.91:
- c = 0.55 extrapolates the trend: local exponent 3.84, from E/ε⁴ = 0.91 → 0.66 over ε = 0.0045 → 0.034.
- c = 0.91 is the smallest-radius run.

At ε_B = 0.106–0.111 this gives a floor of 0.7–1.4e-4. The ratios:

| design file (one boundary for the three QA rows) | E_edge | E/ε⁴ or E/ε³ | ratio to the floor law |
|---|---|---|---|
| QAlp (VMEC ns = 75) | 3.6e-4 | 2.38 | 2.6–4.4 |
| LPQA (DESC test boozmn) | 5.7e-4 | 4.49 | 4.9–8.2 |
| QAreac (VMEC ns = 50, same boundary) | 1.24e-3 | 8.2 | 9–15 |
| QHreac | 2.3e-3 | 0.506 (ε³) | 1.2–1.5 (law 0.35–0.41) |

They rest on six things:

1. **One QA basin and one optimiser** (M13: the precise-QA basin, nfp 2, ι 0.42, K = 200 point sources):
   - Stall levels are uncertain by ±10–20%.
   - K = 400 lowers them by 4–11%.
   - **The linear-model floors are 5× lower** (M13 result, Floors). The stall is an upper bound on the basin's
     infimum, possibly by a factor of up to about 5.
2. **Extrapolation in ε_B by 3.1–3.2×**, which is about 100× in ε⁴. There are no optimised data beyond ε = 0.034
   (ρ_max = 0.3), and the design edge corresponds to ρ ≈ 0.95 Δ. This is the largest single uncertainty. Fifth- and
   higher-order terms could move the edge floor either way.
3. **The design-side E** carries a factor 3 or more from equilibrium resolution (Error 3).
4. **The same statistic and the same place.** Both sides are E at the outermost surface, and both profiles peak
   there. Deeper inside, the designs are 10²–10⁴× above the law. This part is robust: the M13 optimum shows that
   about 1% field change removes the near-axis E of precise QA.
5. **QH is weak.** The law comes from two unconverged runs at ε ≤ 0.070, while the design edge is at ε = 0.166.
   Unconverged means the true QH stall is lower, so the 1.2–1.5× is again only a lower bound on the gap.
6. **Mirror units.** ε_B = \|b_{1,N}\|/B₀₀ is measured on the surface on both sides. This is robust, and it removes
   the Δ/a/R ambiguity that caused the slip.

**What is robust:** the floor is about 1e-4 in E at the precise-QA edge, roughly one order of magnitude below
the published precise designs, not four. Every correction above moves the ratios by less than a factor 2 to 3.
**What is not:** the specific factors (3.4–9, 2.5), and any statement that the designs *sit at* the barrier.

## Relation to the graph

- **358b7994** (open; M13 floor). Not contradicted. Its text omits the unit of ρ and the statistic, and that is what
  caused the slip. Proposed addition to its notes:
  > ρ is in units of Δ = the outboard axis–boundary distance at φ = 0 of the DESC precise QA (0.0854 R₀). F is the
  > root sum over the six lines of (rms of the non-symmetric |B|)/B₀₀. Per-mode fourth-order amplitudes are
  > c₄ ≈ 2.5–4e-5 ρ⁴. In the two-term residual E of 365e972e, the stall at ρ_max is
  > E ≈ (0.66–0.91) ε_B⁴, with ε_B = |b₁₀|/B₀₀ at ρ_max ∈ [0.0375, 0.3] (local exponent 3.84). E/rms ≈ 5–6.
  > Extrapolated to the precise-QA edge (ε_B ≈ 0.11) this is about 0.7–1.4e-4. [numerical, CLAIM; M291, corrected by
  > its referee: swarm/M291/review/m13_E_ref.txt]
- **New fact (proved, ACCEPTED). First-order vacuum transform identity and torsion budget.**
  - Hypotheses: a smooth vacuum field, an elliptic closed axis with κ > 0, Boozer angles, a nonvanishing first
    harmonic of |B| with phase θ − Nφ_B + χ(φ_B), any integer N. With c = B̄/B₀, w = |B₁|²/(κ²B₀B̄) and e the
    elongation of the first-order normal section:
    (ι₀ − N)∮w(e + 1/e) dφ_B = −2∮τ w dl − ∮χ′ w(e + 1/e) dφ_B.
  - Consequences: |ι₀ − N| ≤ T*_w + ‖χ′‖∞, with T*_w = ∮|τ|w dl/∮w dφ_B. With QS through degree 1,
    |w₀| ≤ T* = ∮|τ|κ⁻² dl/∮κ⁻² dφ_B. Equality holds iff the sections are round and τ has one sign.
  - If T*_w ≤ (1−q)|w₀|, the explicit first-order bound (T2) holds.
  - Closure lemma: a closed curve with κ, τ within ε of constants has |τ_m| ≤ εωL/√2.
  - Evidence: `swarm/M291/sigma_sym.txt` (exact) and the referee's re-derivation `swarm/M291/review/sigma_flow.txt`.
    Numerically ≤ 0.5% on four vacuum designs (`identity.txt`). It is the period integral of the omnigenous
    σ-equation (Plunk–Landreman–Helander 2019). Designs use 51–66% of T*.
- **cb049dac** (proved). Proposed note:
  > M291: in the filled-core (Boozer-disk) version the sampling step is explicit: c_samp = √(λ*/3) = 0.0305 for
  > t = (1/3, 2/3, 1), and 0.0824 at the optimum (axis plus two at t = 0.52, 1). This gives
  > C₁ ≥ c_samp Γ_L L⁻⁴ − M₅a₀ [ACCEPTED]. The only nonconstructive number is the jet gap Γ. An explicit Γ follows
  > from a quantitative P5 stability (Q1) [accepted in outline]. Γ degenerates only where the axis tends to a planar
  > circle. As w₀ → 0, C₁ → 0 only for N = 0. The trace exclusions ±⅓, ½ and ℤ∖{0} are not needed in vacuum for the
  > disk version [ACCEPTED, nonconstructive]. Near the circle, Γ_min ≈ c√|w₀| [heuristic].
- **365e972e**: unchanged. It is used, not extended.

## Open questions

1. **(Q1)** Quantitative stability of the vacuum P5 classification: does a degree-0..4 jet residual ≤ ε force
   |κ − κ_m|, |τ − τ_m| ≤ Cε^α? For which α, and with which C, in terms of the class bounds?
2. Does the QA floor law E ≈ c ε_B^~3.8–4 continue to ε_B ≈ 0.11 (ρ_max ≈ 0.9 Δ)? And is the M13 stall the basin's
   infimum (the linear-model floors are 5× lower)?
3. What is the resolution-converged E(s) of precise QA and precise QH? (The public test files differ by 3× for
   one boundary.)
4. Do converged QH stalls scale as ε³ or as ε⁴, and with which coefficient? The jet theorem does not explain a
   third-order floor at w₀ = 2.76.
5. Is the floor better parametrised by T* (torsion budget) or by w₀? (Lane's §5 hypothesis.)
6. Reconcile the P2 fourth-order floor of 0.10 ε² (a near-axis-equation residual) with the M13 law (open from the
   brief).

## What it answers

- **Brief item 1 (explicit constants): not achieved, and the gap is localised.** The sampling step, the closure step
  and a first-order barrier for torsion-poor axes are explicit. C₁ and a₀ are not; they need Q1. This is the
  "likely failure point" BRIEF_NOTES predicted, now made precise.
- **Item 2 (parameter dependence): answered** in nonconstructive form, by Verdicts 9, 10 and 12, plus a heuristic
  rate.
- **Item 3 (true constant): not done** beyond M13's upper bound.
- **Item 4 (designs): answered at CLAIM level**, and the most valuable output is the units correction. The
  premise of BRIEF_NOTES ("four orders below the designs") was wrong, and the lane found it. After my corrections,
  the reading is that the floor is within about one order of magnitude at the edge, with every number an upper
  bound on the floor.
- **Premise check.** The brief asked what the user wanted: an explicit constant and its design meaning. It also
  correctly anticipated the P5 gap. Nothing here moves the exact problem: the statement is vacuum, small-radius and
  nonresonant.

## Tools and techniques

- **Boozer-free E** (`review/e_noboozer.py`, about 60 lines). It evaluates the two-term residual from wout Nyquist
  data through B·∇ and B×∇ψ·∇, with no Boozer transform and no truncation in m_boz/n_boz. It is a cheap second
  exporter for any Boozer-based QS statistic, and it isolated the ns-dependence above. It is worth moving into
  `qslib`.
- **Mirror units** E/ε_B^k for comparing floors across different radius definitions. They should be the standard
  for any floor that enters the graph.
- **(T) as a design diagnostic.** |w₀|/T* (the torsion-budget use) and 2/⟨e+1/e⟩ (the elongation cost) are cheap
  axis-level quantities. The kinematic derivation (`sigma_flow.py`) covers currents too (τ → τ − μ₀J/2B₀). It is
  also the natural starting point for Q1, because it isolates exactly where torsion enters.

## Important

1. **The design numbers the user will read must be corrected** (Errors 1–3):
   - Precise QA: 2.6–8× above the extrapolated QA basin law, not 3.4–9×.
   - Precise QH: 1.2–1.5× above the unconverged QH runs' law (0.35–0.38 ε³), not 2.5× above 0.2 ε³.
   - "QA reactor 12–16×" is the same boundary at lower ns, and it shows a 3× resolution spread in the design-side E.
2. **The direction of the bound** (Error 4): these are upper bounds on the floor. They show that the barrier is
   *not shown to be negligible*. They do not show that the designs *sit near* it.
3. **358b7994 should state its units and statistic** (proposed text above). Its present wording invited exactly
   the 1e-8 misreading.

## Next steps

1. **Fix** Errors 1–2 in `m13_E.py`, `design.py` Part A and `table.py`, and rewrite result.md's Summary 1, §1, §4
   and §5. This is small: an orchestrator edit or a 30-min lane continuation.
2. **Outward continuation of the M13 QA basin to ρ_max 0.5–0.9** (lane's §8.4). It is the only test of the
   extrapolation that the design reading rests on. It runs on the cluster: about 4 cores, 6 GB, 2–4 h per stall.
3. **Design-side convergence.** Evaluate E(s) on the published high-resolution precise QA/QH data (Zenodo
   10.5281/zenodo.5645412), or rerun VMEC/DESC at ns ≥ 150 and mpol, ntor ≥ 12. Neither code is installed, so this
   needs the orchestrator. Use `review/e_noboozer.py` for the evaluation.
4. **Converged QH stalls** (M13 QW0625/QW125 continuation), to settle order 3 or 4 and the coefficient.
5. **Q1 as a proof lane.** Linearise the vacuum P5 rows about constant (κ, τ, tilt), using the kinematic form of
   (T). Expect a Hölder exponent if the linearisation is degenerate.
6. My suggestion: report floors to the user **only as a pair**:
   - (upper) the achieved basin law, which says how much better a design could get within its basin;
   - (lower) the rigorous C₁, which says what no design can beat.

   Until Q1 is done, the lower bound is just "positive", and the design reading should be phrased as a cap on
   possible improvement, conditional on assumptions 1–2 above.
