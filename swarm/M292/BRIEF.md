# M292 · Why the meeting angles on Γ₀, Γ₁, Γ₃ are, or are not, rational: a structural lane

## The problem

"Fourth-order QS jet" means the **strict** notion of M278: the six P5 rows, plus solvability of the degree-4 radial
force equation (R4), plus (R5₀) where it applies ([M278 result §1](../M278/result.md), [review verdict 1](../M278/REVIEW.md)).

By [M278 Theorem 1(b)](../M278/result.md) (l. 80–110; conditional on (K) and on the jet form of `365e972e`, which are not
part of this lane), a strict jet with a closed embedded non-circular axis is a real point of one of three curves:

- **Γ₀:** λ = n/ω = 1, no transport, shear j₂ = n(1−2AI₂²)/4, M23's F₄ = D₄ = 0 ([M23 §7](../M23/theorem.md), `3a5e47e5`);
- **Γ₁:** λ = 1, quadratic pair V = n(1−2AI₂²)/4 ≠ 0, j₂ = 0, F = D₁ = 0 (`cba99382`, [X164 controls](../X164/controls.md));
- **Γ₃:** λ = 2, cubic pair of index one, j₂ = ω(Hω²−1)/2 ≠ 0, F_s = G_s = 0, irreducible factor P(A,v) of bidegree
  (7,13) ([M278 §3.3](../M278/result.md), [curve.py](../M278/curve.py) → [curve.txt](../M278/curve.txt); review verdict 5).

Domain: A > 1, ω² > 0, p_ψ(0) ≠ 0, and the guards of each curve.

On all three curves the axis has
- K = k² = A + B cos 2ω(l−l₀), with A² − B² = 1 (units k_max k_min = 1);
- τ = α − ω/K, with α = I₂ + (1−λ)Aω.

The axis is even about each curvature extremum. One curvature period (a **cell**) is the product H₂H₁ of the
half-turns about the principal normal lines at two successive extrema. The axis closes after q cells exactly when the
lines coincide (q = 1), or when they meet (z = 0) at an angle θ with θ/π = p/q ([X151 periodic.md, The spatial test](../X151/periodic.md);
M185 review verdict 1, ACCEPTED). Then q is the number of field periods.

**The question.** Is there a **structural** reason why the meeting angle θ is rational, or why it never is, at the
meeting points of Γ₀, Γ₁ and Γ₃? Find the right objects and definitions, and decide closure (`b99627ae`, extended by
Γ₃) by them. Do not decide it by checking denominators one by one.

## What is known

- **Closure is a property of the space curve alone.** z, θ and closure depend only on the three numbers (A, ω, α).
  So two things meet:
  - a geometric three-parameter family of curves, with its meeting surface {z = 0} and its angle function θ;
  - three algebraic curves Γ_j in the same parameter space, cut out by the QS rows.

  Closed axes in the geometric family exist for every p/q in the range of θ: a two-parameter family sweeps the angle,
  as at P4 ([M185 BRIEF_NOTES](../M185/BRIEF_NOTES.md), dimension count). The question is how Γ_j sits relative to
  that web.
- **Meetings exist and are locally finite.** Γ₀ and Γ₁ each have a certified nonparallel meeting, and the zeros of z
  are locally finite ([M185 REVIEW](../M185/REVIEW.md), "Proposed additions", CLAIM pending check). On Γ₃ the meetings
  are discrete (M278 review verdict 9, CLAIM). Numerically there are infinitely many on every curve. M185 found no
  algebraic pattern in the angles, and its exclusions by small denominators were rejected.
- **Numerical angle data, to test ideas against** (CLAIM, float). Sources: [M185 brief/scan.txt, scan2.txt](../M185/brief/),
  [M278 closure_scan2.txt](../M278/closure_scan2.txt), and a summary in [brief/angles.txt](brief/angles.txt).
  - Γ₁, 4.85 ≤ A ≤ 24.8: θ/π alternates in 0.398–0.433 and 0.566–0.602, moving slowly toward 1/2.
  - Γ₁ toward A → 1: nearly parallel lines (θ/π within 3·10⁻⁷ of 0 or 1).
  - Γ₃ α: θ/π moves toward 1/2.
  - Γ₃ β: 175 meetings whose folded angle sweeps [0.009, 0.41].
  - Γ₀: four meetings up to A = 4.78. Its large-A end is unexplored.
- **Two observations by the brief writer.** Each has a short proof by hand and is checked numerically to 10⁻³⁰
  ([brief/bishop.py](brief/bishop.py) → [brief/bishop.txt](brief/bishop.txt)). Write A = cosh ρ.
  1. **Constant elongation.** The first-order cross-section matrix M = [[1/k, 0], [kσ, k]], with σ = D log k/ω, has
     det M = 1 and tr MMᵀ = K(1+σ²) + 1/K = 2A ([X313 route, compactness argument](../X313/route.md)). So the
     first-order elliptic cross-section has constant elongation e^ρ along the axis. Its shape point σ + i/K stays at
     hyperbolic distance ρ from the round shape i.
  2. **Two-frequency curvature.** Since ∫ω/K dl = arctan(e^{−ρ} tan ωl), the parallel-transport (Bishop) complex
     curvature is
     k e^{i∫τ} = e^{iαl} (cosh(ρ/2) e^{−iωl} + sinh(ρ/2) e^{iωl}).
     It has two frequencies, α ∓ ω. The frame equation is therefore a 2×2 SU(2) system whose coefficients are
     trigonometric in ωl, and θ is the rotation angle of its monodromy over a cell. That it is of doubly confluent
     Heun type in x = e^{2iωl} is a heuristic reading, not checked.
- **A three-term recurrence for z.** X312 writes the tangent projection on the cell's rotation axis in even Fourier
  modes. They satisfy D_j z_j = C_{j−2} z_{j−2} + C_j z_{j+2} ([X312 jacobi.md](../X312/jacobi.md)). There the
  recurrence is used to certify z ≠ 0 at boxes; it is also a continued-fraction description of the meeting surface.
- **The exact conic data in two engines:** M278's X87 scripts and the referee's X162 ring
  [swarm/M278/review/conic_x162.py](../M278/review/conic_x162.py) (in git). A certified closure tool:
  [X158 closure.py](../X158/closure.py).

## What is wanted

Ideas and definitions that explain the meeting angle, each with a grade (`rules/COMMON.md`). Some directions, none
prescribed:

- **An invariant or conserved quantity.** Something along the geometric family or along Γ_j that fixes θ, or bounds
  how it varies.
- **An interpretation of θ:**
  - as a rotation number or Floquet exponent of the Hill system above;
  - as a monodromy or holonomy, for instance of the first-order shape flow in the hyperbolic plane, whose Riccati
    equation fixes the transform;
  - through isomonodromy (doubly confluent systems deform by Painlevé III), or through an algebraic or arithmetic
    structure of Γ_j.
- **A reformulation of closure** as a checkable property. Examples:
  - coexistence of periodic solutions of the q-cell system, which singles out q = 1 and q = 2;
  - an unlikely-intersection statement (two conditions on a curve);
  - a reason why the algebraic QS conditions and the transcendental closure web are, or are not, independent.
- **New definitions** where the existing variables (A, v = I₂/n, n²) hide the structure. One candidate is the
  elongation ρ together with the two frequencies.

For each idea, say whether it decides closure, decides it for part of Γ_j (an end, one curve, q = 1 or 2), or only
reformulates it. Test every idea against the angle data. The data are a check, not the method.

**If it works:** closure on strict fourth-order jets is decided, or reduced to a named structural statement. A
counterexample could then live only where that statement fails. Name the place.

**If it fails:** an explanation of why no structure links the QS curves to the closure web. For example, closure may
turn out to be a transcendence statement of a known hard type. That would also be a result for `b99627ae`.

## Setup

Repository (main checkout). Fable 5.2 xhigh, cores 10–11, 3 GB, time limit 4 h. The lane has the cluster
(`rules/CLUSTER.md`).

## Reading

- [M278 result.md](../M278/result.md): Theorem 1 and §3.3. [M278 REVIEW.md](../M278/REVIEW.md): verdicts 1, 5, 9 and
  open question 4.
- `b99627ae`, [M185 BRIEF_NOTES.md](../M185/BRIEF_NOTES.md) and [M185 REVIEW.md](../M185/REVIEW.md).
- [X151 periodic.md](../X151/periodic.md), [M23 theorem.md §§7–8](../M23/theorem.md), [X312 jacobi.md](../X312/jacobi.md).
