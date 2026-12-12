# X140 brief notes (brief writer, Claude Opus 5.5, 12 Dec 2026)

**Closest earlier work.**
- **S5** (`rounds/R21/strategy/strategy.tex` ll. 461-667, unrefereed) proposes the whole argument: witness recovery,
  the integer case and periodic return. Its own checks are in `axis.py` / `axis.txt`: 17 symbolic identities, its
  own derivation.
- **Closed-axis theorems for pairs:** M147, M154 and M156 ([f27f23fa], [568b700f], (N) [2f15dd88], Lean [a221f893]).
  W ≠ 0 at a point of Γ forces a Killing circle. The rest, W ≡ 0 on Γ, is the open fact [b43e3abd]; no lane has
  worked on it.
- **Vacuum shells:**
  - X10 Theorem 4 [f362d280]: dF∧dG ≢ 0.
  - X72 §12 [3a5d9eb7]: QS on an inner collar near a torus of revolution forces the azimuthal field; in outline.
  - X72 §5 [d67d502a]: generic domains are nowhere QS.
  - M139 B' [2f12e9fa]: flat shells with a strain condition.

  None of them continues a shell to its axis.
- **R19's physics assessor** (`rounds/R19/N_to_physics.md`, point 2) named the gap of (N) at ι₀ = N, where the flux
  Hessian vanishes. That is S5's integer case.

**What is new.**
- Propagating a vacuum QS shell, or an accumulation of QS tori, to the axis through the supplied smooth foliation:
  the analytic quotient X/W, the return map and the removal of poles on whole circles.
- The integer case ι₀ = N for a definite label: the first work on [b43e3abd], and the gap of (N) for Question 1 in
  vacuum.
- The closed-line plateau, by the phase form of the whole waveform.

**First test** (cores 0-3, about 16 s wall per run).
- The script: `swarm/X140/brief/moment_check.py`, with output `moment_check.txt` (sha256 8178f284…). Its planar
  variant: `moment_check_planar.py`, `moment_check_planar.txt`. Run as
  `SW_TIMEOUT=1800 SW_THREADS=1 swarm/sw run X140 swarm/X140/brief/moment_check.py`.
- The target was S5's key identity for the integer case, D_J(ΔG/4) = −4S'' on a closed axis with G = O(r³). I tested
  it by a route independent of S5's matrix calculus:
  - Frenet tubular coordinates with the exact metric (inverse checked);
  - a general harmonic χ = L + Σ c_mn(L) aᵐbⁿ through degree 5, solved from the Laplace equation;
  - F and G as truncated series, with G = 0 imposed to degree 2.
- **Result, exact symbolic (CLAIM, internally checked):**
  - The degree-1 conditions give A_⊥ = (−κ'/κ, −τ; −τ, κ'/κ), as S5 says.
  - Two degree-2 conditions fix the free 3-jet. The third becomes 4κ³E', and ΔG on the axis is 8E'.
  - The 4-jet coefficient (c13) cancels from D_J ΔG.
  - **D_J(ΔG/4) + 4S'' = 0 on-shell**, checked twice:
    - with E' = 0 solved for τ' (generic torsion); on-shell S'' is nonzero, so the check is not vacuous;
    - on planar axes, solved for κ''. There both sides vanish.
  - My off-shell residual differs from S5's off-shell form, which depends on how the overdetermined degree-2 system
    is solved. It vanishes on-shell, and only the on-shell identity is used.
- **By hand:**
  - ∂_bΔ(Q Q_b) = (tr D²Q) Q_bb + 2|D²Q e_2|² > 0 for definite Q. This is S5's sign bracket.
  - The transverse variational equations a' = −xa, b' = −2ya + xb, with linear return the identity, give
    ∮τ/κ² = 0. This agrees with the assessor's first-order reading of ι₀ = N.
  - On r_1 > 0: S = r_1 h + wy/2 and S' = r_1 h'. With E' = 0, S constant and ∮τ/κ² = 0, Γ is a circle.
- So the algebraic core of the integer case stands. I did not test steps 1 and 3; they are analysis, not algebra,
  and an hour gives no decisive computation there.

**Likely failure point.**
1. **Step 1, where the smooth and analytic categories meet.**
   - V = X/W is analytic in the original charts, but its constancy on circles is read in smooth action-angle
     coordinates.
   - A smooth curve can be infinitely tangent to the analytic zero set of W. Two steps need care there: S5's
     "finite order in s at some angle" across a bad circle, and the flatness used for accumulation.
   - Smoothness of u at the core needs smooth action-angle coordinates for a definite label (an isochore Morse
     lemma), and a smooth ι(s) up to s = 0.
2. **Step 3**, the local analysis of the zeros of R = ⟨f_t²⟩: S5's regular complex zero and rank-one zero cases,
   and "the local extensions agree by density".
3. **Time.** S5 sized lane 2 as three proof assignments, and this is one lane of 4 h. Expect (A) with steps 1-2,
   possibly 3. Accumulation (B) and step 4 may stay partial.

**Recommendation: launch.**
- It is the cleanest negative result in reach for 2.a. If it works, no nonsymmetric vacuum equilibrium with a
  definite axis label has a QS shell, or QS tori accumulating at a regular level, even with varying pairs.
- As a by-product, step 2 closes (N)'s gap at ι₀ = N for definite labels, so Question 1 in vacuum would be settled
  for them. This also serves the user's Question 1.
- What it does not touch: isolated QS tori (Question 2 itself, and 2.b with two tori), degenerate labels,
  accumulation at the axis, and every field with current. X141-X143 address isolated tori.
- If there is room, step 3 (closed lines) splits off cleanly as a second lane.

**What the brief changed against the problem as given.**
- It names the endpoint after witness recovery: (N) together with the W ≠ 0 theorems [f27f23fa] and [568b700f]. So
  the only case left is W ≡ 0 on Γ, which is the integer case, a subcase of [b43e3abd] and the assessor's ι₀ = N gap.
  It asks for the integer case as a standalone theorem about pairs, for Question 1.
- It states the definite-label hypothesis as a property of the foliation, invariant under relabelling.
- It adds the caution from [93d5fe31]: non-Killing local germs with W ≡ 0 exist, so step 2 must use that Γ is
  closed.
- It asks the lane to check that the axis identity of [9307579c] (W = −Hess ψ(∇F×B, ∇F×B), stated for elliptic
  axes) does not use ellipticity.
- It records the first test, so the lane does not redo the algebra first.
- It makes step 4 optional, and asks for accumulation at the axis and at the outer edge to be stated as outside the
  theorem or covered.

**Remarks for the orchestrator.**
- The ι₀ = N gap of (N) is noted only in `rounds/R19/RESULTS.md`, not in the graph, as far as I found. The record
  referee could add it to [b43e3abd]'s notes when this lane is reviewed.
- Nothing is committed; the scripts are in `swarm/X140/brief/`.
