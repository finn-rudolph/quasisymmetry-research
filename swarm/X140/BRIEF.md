# X140: a vacuum QS shell continued to its axis through the normalized witness (2.a, and accumulation in 2.b)

Round 21's aim (`rounds/R21/aim.md`): examples for Section 2 of `OPEN_QUESTIONS.md`, or evidence that none exist. The
user, 12 Dec: the field itself must not be axisymmetric. So a proof that B is axisymmetric excludes a configuration,
whatever its foliation does.

This lane audits and completes lane 2 of the strategy agent S5 (`rounds/R21/strategy/strategy.tex`, Sec. "From a
shell inward, and from infinitely many tori", ll. 461-667). S5's text is unrefereed: a proposal, not an input. Every
step you use must be re-derived or replaced, and its inputs named and graded.

## The problem

**Setting (vacuum).**
- U is a solid-torus neighbourhood of a closed embedded curve Γ, with B smooth, curl B = 0, div B = 0 and B ≠ 0 on U.
  Γ is a field line.
- ψ is a smooth function on U with ψ = 0 on Γ and B·∇ψ = 0. Its regular levels S_s, 0 < s < s_*, are embedded tori
  nested around Γ. In vacuum ψ is supplied with the field, not determined by it.
- Quasisymmetry on S_s is the Boozer form of `OPEN_QUESTIONS.md` §2: B = b_s(Mϑ_B − Nφ_B) on S_s, with b_s nonconstant
  and (M, N) coprime.
- **Hypothesis (definite label):** the foliation has a smooth defining function whose transverse Hessian on Γ is
  definite. This is S5's "Morse–Bott core" or "definite supplied axis label". It is a property of the foliation:
  relabelling ψ → Λ(ψ) does not change it.

**Claims to prove or refute.** In this setting B is axisymmetric (u Killing, B = c∇φ about a line) if either:
- **(A) interval:** every S_s with s_1 < s < s_2 is QS with one pair (M, N); or
- **(B) accumulation:** infinitely many QS leaves accumulate at a regular level s_∞ ∈ (0, s_*), and the pairs may
  vary along the sequence.

Do (A) first, then (B). S5's argument has steps 1-3; step 4 is optional. ι(0) is the rotational transform on Γ.

1. **Recover the witness** (S5 §"Proposed vacuum continuation with smooth leaves").
   - Coordinates: the potential sections {χ = t} of B = ∇χ, the return map P, and action-angle coordinates (s, θ)
     of the supplied circles.
   - The quotient X/W, with X = ∇F × ∇G and W = X·B, is analytic. Continue its identities from the shell, or from
     the sequence by flatness. Then remove the poles on whole circles.
   - The aim: a C^∞ pair (B, u) on a neighbourhood of Γ in the sense of `lean/statements/N.md`, with
     u = ∂_t + λ(s)∂_θ and flux primitive dψ_u = −λ(s) ds. The case M = 0 should be excluded separately.
   - Then λ(0) ≠ 0 makes Γ elliptic, which (N) excludes. Otherwise |M| = 1 and ι(0) = N/M: the integer case.
   - Deliverable: the pair, or a precise regularity gap (where u fails to extend, and why).
   - S5 assumes dense irrational tori here.
2. **The integer case** (S5 §"A binormal identity for the exceptional integer case"). A pair along a closed Γ whose
   flux primitive is ψ_u = Λ(s), with s definite and Λ'(0) = 0 (so W ≡ 0 on Γ), should be the azimuthal field.
   - S5's route: the on-axis identity D_J(ΔG/4) = −4S'', with J = κ e_2, x = κ'/κ, y = τ, r_1 = x² + y²,
     E = r_1 + κ²/4 and S = xy' − yx' + (E + r_1)y (X62's S). The cubic part of G is G_3 = c·κ·Q·Q_b, with Q the
     quadratic part of s in normal coordinates and c proportional to λ'(0). Its binormal moment is c times a
     positive integral, so λ'(0) = 0. Next S is constant, E is constant and ∮τ/κ² = 0, so Γ is a circle. Last, a
     harmonic leading-term argument gives the azimuthal field.
   - State this step as a standalone theorem about pairs, in the language of `N.md`, if it holds.
3. **Closed lines** (S5 §"Periodic return and the winding of an entire waveform"). On a rational plateau P^q = id
   holds throughout by analyticity. S5's proposal has two cases:
   - M = 0: a line-field winding contradiction;
   - M ≠ 0: the waveform phase form α = ⟨f_t df⟩/⟨f_t²⟩, closed with ∮α = 2πγ ≠ 0 on a good circle. Removing the
     zeros of R = ⟨f_t²⟩ gives a Stokes contradiction, or a local elliptic pair at another closed orbit, which (N)
     excludes.

   No Hessian hypothesis is used. An analytic return either has dense irrational radii or a rational plateau, so
   steps 1-3 cover (A) and (B) for definite labels.
4. **Optional: degenerate labels** (S5 §"A further reduction for degenerate supplied labels"). This step reduces to
   a rank-one normalized Hessian. It rests on a derived link to X62's accepted periodic theorem; verify that link
   separately. Do it only after 1-3.

## What is known

- **(N)** ([2f15dd88], Lean `QS.N` [a221f893]): no C^∞ pair along a closed curve is elliptic at a point of the curve.
  The text: `lean/statements/N.md`. Its exact source: `swarm/M156/composition.tex` §0.
- **The cases with W ≠ 0** (graph): if a pair has W ≠ 0 at one point of Γ, Γ is a Killing circle with h_F > 0
  ([f27f23fa]). At h_F = 0 such a pair is impossible ([568b700f]).
  - So once the pair is recovered, the only case left is W ≡ 0 on Γ. On Γ, W = −Hess ψ_u(∇F×B, ∇F×B) ([9307579c];
    it is stated there for elliptic axes, so check that its derivation does not use ellipticity). So W ≡ 0 means
    λ(0) = 0: S5's integer case.
  - This is a subcase of the open fact [b43e3abd] (closed QS vacuum axes with W = 0; no lane has worked on it).
  - It is also the gap ι₀ = N that R19's physics assessor named for (N): `rounds/R19/N_to_physics.md`, point 2.
    The assessor's example, by a first-order reading: planar quasi-axisymmetric axes (ι₀ = 0).
- **A caution for step 2:** local non-Killing vacuum QS germs with W ≡ 0 exist ([93d5fe31]). A proof of the integer
  case must therefore use that Γ is closed, and the definite label.
- **Other inputs.**
  - C7 [edee85c6]: a vacuum field with G = B·∇F ≡ 0 is symmetric.
  - X10 Theorem 4 [f362d280] (`swarm/X10/theorem.md`): on a vacuum shell with a weak-QS foliation, dF∧dG ≢ 0.
  - [46c1e2cb]: on nested tori with dense irrational lines, every frame symmetry of B/|B| is a constant multiple of u.
  - [950a3d5f]: |B| is constant on Γ under the two-term condition, but only on the whole punctured tube.
- **The single-torus equivalence** (S5 §"The test on a single torus", eqs. (minor), (phase), ll. 58-94):
  - Boozer angles come from the closed coframe on the leaf.
  - The resonant case Mι = N has kernel ∥ B, and G = 0 on that leaf.
  - On a shell or an accumulating sequence, resonant leaves give G ≡ 0, so C7 applies.
- **First test (brief writer; CLAIM, internally checked):** S5's on-axis identity holds, by an independent route.
  - The route: Frenet tubular coordinates, a general harmonic χ through degree 5 solved from the Laplace equation,
    and G = O(r³) imposed order by order. No use of S5's matrix calculus or `axis.py`.
  - What came out:
    - The degree-1 conditions give the normal Hessian block (−κ'/κ, −τ; −τ, κ'/κ).
    - Two of the three degree-2 conditions fix the free 3-jet. The third is then 4κ³E', with
      E = (κ'/κ)² + τ² + κ²/4. On the axis ΔG = 8E'.
    - The 4-jet drops out of D_J ΔG (J = κ e_2).
    - D_J(ΔG/4) + 4S'' = 0 exactly, on the torsion branch and on the planar branch. On planar axes both sides vanish.
  - Hand checks:
    - ∂_bΔ(Q Q_b) = (tr D²Q) Q_bb + 2|D²Q e_2|², which is positive for definite Q.
    - The variational equations a' = −xa, b' = −2ya + xb give ∮τ/κ² = 0 at linear return identity. This is the
      assessor's first-order reading of ι₀ = N.
    - S = r_1 h + wy/2 and S' = r_1 h' (w = κ², h S5's coefficient on r_1 > 0).
  - Off-shell, the residual differs from S5's stated off-shell form, but it vanishes on-shell. S5's off-shell form
    is not needed.
  - Files: `swarm/X140/brief/moment_check.py`, `moment_check_planar.py` and their `.txt` outputs.
  - So the algebraic core of step 2 stands. The risk of the lane is in the analysis of steps 1 and 3.

## What is wanted

`swarm/X140/result.md`, in order of priority:
1. The interval theorem (A) for definite labels: steps 1-3 as complete written proofs. Or the first step that fails,
   with a counterexample to the step or the exact missing estimate.
   - State the hypotheses exactly: smoothness class, the definite-label condition, where density of irrational
     tori enters.
   - Name each input with its grade.
   - Write the derivation of the on-axis identity in your proof. The brief writer's script is a second route you may
     cite.
2. The accumulation theorem (B), with varying pairs: what changes against (A), and where the limit level must lie.
   Say what is known for accumulation at Γ itself. S5's small-radius test (ll. 237-240) covers a strict local
   extremum of |B| on Γ with κ ≠ 0. Accumulation at the outer edge is not covered.
3. The integer case as a standalone theorem about pairs (step 2), if it holds. It is useful beyond 2.a, for
   Question 1 and [b43e3abd].
4. Optional: step 4.

**If it works:**
- No nonsymmetric vacuum equilibrium with a definite axis label has a QS shell, or QS tori accumulating at a regular
  level, even with varying pairs.
- In vacuum, Question 1 is then settled for every smooth nested foliation with a definite label, including
  ι₀ = N, which (N) alone leaves open.

**Where a counterexample can still live then:**
- isolated QS tori in vacuum: Question 2 itself, and 2.b with two tori. The continuation needs an open set or an
  accumulation point, so this lane teaches nothing there; S5's lanes 3-5 (X141-X143) work there.
- degenerate axis labels (rank one after step 4);
- accumulation at the axis;
- every field with current, force-free or with pressure. For analytic pressure equilibria a shell propagates by S5's
  "two easy continuations" to Question 1 with pressure, which is open.

**If it fails,** the failing step locates the open place:
- step 1: shells whose witness does not reach the core (report the gap);
- step 2: vacuum shells with ι(0) ∈ ℤ (|M| = 1), the case of the assessor's planar QA axes;
- step 3: closed-line vacuum shells, where the foliation is free.

Report a counterexample to any of S5's intermediate claims at once, in the status line.

## The angle

From the problem: use the shell's own normalized witness and end at (N) and the W ≠ 0 theorems. Do not set up a new
near-axis expansion. The route is yours.

## Setup

- Model: Codex gpt-6.3-astra (Astra), Persistent, under the same four-hour limit.
- Rules: a repository research lane (`rules/LANE.md`, `rules/COMMON.md`).
- Cores 0-3, 3 GB.
- Time limit: 4 h from the start.
- The lane has the cluster (`rules/LANE.md`, Cluster); the first test took about 16 s per run.
- Write only in `swarm/X140/`.

## Reading

- `rounds/R21/strategy/strategy.tex`: ll. 58-94 (the single-torus test) and ll. 461-667 (the shell section through
  "Where I would start on rank one").
- `lean/statements/N.md`; `swarm/M156/composition.tex` §0.
- `swarm/X10/theorem.md`, Theorems 1 and 4.
- `swarm/sw facts show` for f27f23fa, 568b700f, 9307579c, b43e3abd, edee85c6, 93d5fe31.
- `rounds/R19/N_to_physics.md`, point 2.
- `swarm/X140/BRIEF_NOTES.md` and `swarm/X140/brief/`.
- Step 4 only: `swarm/X62/lane/result.md` (the reduced equations (1)) and [409e2084].

Started 2026-12-12 15:09 workstation time. Finish by 19:09.
