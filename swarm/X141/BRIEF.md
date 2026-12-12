# X141: one analytic vacuum torus with resonant quasi-axisymmetry, by a moving Neumann boundary

Round 21's aim (`rounds/R21/aim.md`): examples for Section 2 of `OPEN_QUESTIONS.md`, or evidence that none exist. This
lane takes Question 2 (one exactly quasisymmetric flux torus) with a field that is itself not axisymmetric (the user,
12 Dec). Source: the strategy agent S5, lane 3 (`rounds/R21/strategy/strategy.tex`, Sec. "Recommended lanes",
item 3, and Sec. "An intrinsically nonsymmetric vacuum search"). S5 is unrefereed. The parts this lane needs were
re-derived by the brief writer; they are listed under "What is known".

## The problem

**Setting.** Use cylindrical coordinates (R, φ, z). The *reflection class* consists of embedded solid tori Ω invariant
under φ ↦ −φ and close to a solid torus of revolution Ω₀. Start with the round one: its meridional section is the disk
of radius a about (R, z) = (1, 0). For such an Ω:
- B = ∇χ is its Neumann vacuum field. Here χ is multivalued harmonic with ∂ₙχ = 0 on ∂Ω and period 2π around the hole.
- F = |B|² and G = B·∇F.

**Prove or refute.** Near Ω₀ there are real-analytic Ω in the reflection class with:
1. G = 0 on ∂Ω;
2. No line exists about which all rotations preserve B itself. Discrete rotations are allowed (09cae4a).
3. F not constant on ∂Ω (expected automatically, since F ≈ R⁻²).

**Why this answers Question 2 in the sense of `OPEN_QUESTIONS.md`.** This is S5's argument; check it in your result.
- The field reverses under the reflection. Wherever B·∇φ > 0, every line closes after one turn, because the
  return map is the identity (X72 §5).
- An analytic ∂Ω lets χ continue harmonically across it.
- Choose nested closed curves in a slightly larger section disk, one of them the section of ∂Ω, and sweep them along
  the field. This gives nested flux tori about a closed field line, with ∂Ω an interior regular leaf.
- On ∂Ω the rotational transform is ι = 0 in the reflection marking. So G = 0 says exactly that B = b(θ_B) in surface
  Boozer angles, with (M, N) = (1, 0) and b nonconstant.

**The kind of QS (read before starting).** The symmetry direction here is parallel to B (Mι = N): this is *resonant*
QS.
- It meets the literal Boozer-angle definition of `OPEN_QUESTIONS.md` (Notation).
- It fails the finite two-term form (with G = 0, (B×∇ψ)·∇B = C·G forces B constant on the leaf). It also fails a
  symmetry field with B×u = ∇ψ.
- In the small reflection class, transverse QS on any compact torus is impossible. The one-turn period function is a
  submersion, so it cannot be constant on a closed curve (X72 §5, accepted in outline). This class can therefore give
  only the resonant kind.

Say in `result.md` which kind you obtain, and don't present a resonant example as a finite-C one.

## What is known

**Formal solvability (literature).** Plunk and Helander, J. Plasma Phys. 84 (2018) 905840205, arXiv:1801.02990
(not in `refs/`), expand about ∇φ and ask for one quasi-axisymmetric (QA) surface.
- At first order the condition is an oblique-derivative problem with exactly two independent solutions per toroidal
  mode (Vekua). See their eqs. (31) and (34) and the text after (34).
- The inhomogeneous problem is solvable at every higher order (§3.2.3-3.2.4). So single-surface QA holds *formally, to
  all orders*.
- Global QA is impossible at first order (their Appendix F).
- With general complex amplitudes a transform ι₂ε² can arise (their eq. 41). In the reflection class ι = 0 exactly.
- There is no convergence proof and no filling argument.
- Sengupta, Paul, Weitzner and Bhattacharjee (`refs/Exact_QS_surface.tex`) give local numerical solutions near an
  axisymmetric surface. Both papers see the perturbation localize on the inboard side.

**The linearization (S5's eqs. (oblique) and (shape), checked).**
- At ∇φ, with h the first variation of χ and ρ the normal displacement of the boundary, δG = 2R⁻⁴(h_φφ − R h_R) and
  ∂_ν h = R⁻²∂_φρ.
- Put h = h_n(R,z) sin nφ and ρ = ρ_n cos nφ. Then L_n h_n = h_RR + h_R/R + h_zz − n²h_n/R² = 0 inside. The
  condition is W_n = R∂_R h_n + n²h_n = 0 on the section curve.
- This is Plunk and Helander's (31), (34) with P₁ = R h_n.
- At a general nearby domain the shape derivative is S5's eq. (shape): Δh = 0, ∂ₙh = div_S(ρB), and
  DG[ρ] = ∇h·∇F + 2B(Bh) + ρ∂ₙG.
- In the reflection class G is odd in φ. So there is no n = 0 equation, while the n = 0 shape stays free.
- For n = 1 the kernel is the rigid motions.

**Brief writer's first test** (numerical, float64, internally checked; `brief/oblique_svd.py`, output
`brief/oblique_svd.txt`, about 10 s on 4 cores).
- **The operator.** T_n : ∂_ν h_n ↦ W_n on the circle, in the exact interior basis of toroidal harmonics, with L² of
  arclength on both sides.
- **Cases.** a = 0.1, 0.2, 0.3 and n = 1 … 64, so a n² up to 460.
- **Kernel and range.** The sampled data suggest one kernel vector per z-parity. For n = 1 these are 1/R and z/R,
  to 4e-16.
- **Smallest nonzero singular value:** c(a)/√(a n²), with c = 1.20, 1.01, 0.83 at a = 0.1, 0.2, 0.3.
- **The next ones** are about √2 and √3 times it (a harmonic-oscillator ladder).
- **Where the small vectors sit.** For a n² ≫ 1 the kernel and the small singular vectors sit at the inboard
  equator. Their poloidal wavenumber is √(n⁴ − n²)/R_in, exactly as predicted.
- **Checks.** Doubling the basis changes nothing in 4 digits. The Legendre log-derivatives agree with mpmath to 3e-16.
- **Reading (heuristic).** The boundary symbol n² + κ cos α − iξ sin α, with κ = √(ξ² + n²/R²), vanishes only at the
  inboard equator, at κ = n²/R. There T_n acts as an annihilation operator in the semiclassical parameter 1/(a n²), so
  its adjoint has no near-kernel.
- **Consequence.** The sampled singular values suggest a uniform right inverse in shape units
  (ρ_n ↦ δG_n, a factor n) at the round reference. Surjectivity and uniform estimates require proof.
- **Not covered:** non-round sections (a flat inboard side makes the maximum of R⁻² degenerate), nearby non-axisymmetric
  domains where modes couple, and nonlinear terms.

**The class and its limits.**
- X72 §5 ([d67d502a], `swarm/X72/lane/result.md` §5, "A generic exclusion inside an integrable vacuum class" and the
  period paragraph after it) covers the reflection-equivariant class: closed lines, nested tori, no transverse
  generator near revolution.
- X72 §12 ([3a5d9eb7]): QS on an inner *collar* of ∂Ω near revolution forces c∇φ. One leaf is not a collar, so there is
  no conflict, but 2.a is closed in this class.
- Filling (S5, "The filling constraint"; Neumann uniqueness): a torus of revolution as ∂Ω forces c∇φ, so the boundary
  itself must move.
- Resonant QS with ∇p ≠ 0 is isodynamic ([bde114cd]), so this route exists only without a pressure gradient.

**Symmetry of the field alone.**
- S5, Sec. "The linear problem", "Intrinsic symmetry check for a branch": a nonzero first variation in some n ≥ 2 rules
  out a Euclidean symmetry near the reference.
- The numerical screen `qslib.acceptance.killing_defect` tests the pair (B, ψ). For the field-only test,
  use just the Lie derivative rows for B and omit the rows for ψ. Supply a proof for any exact example.

## What is wanted

The goal is an existence proof of 1-3, for example for every small amplitude of a seed kernel mode n₀ ≥ 2, together
with the filling and the continuation across ∂Ω. Alternatively, a proof that no such Ω exists near Ω₀.
- The analytic class is needed for the continuation across ∂Ω.
- A Newton or Nash-Moser scheme needs the inverse estimate at non-axisymmetric domains near Ω₀, not only per mode at
  the reference.
- If the proof stalls, give the exact missing estimate.
- If useful, add a nonlinear numerical branch whose residual of G on ∂Ω falls with resolution instead of stalling,
  with the field-only symmetry test and the variation of |B|. That is a CLAIM (numerical), not an example.

**If it works.** Question 2 has a positive answer in the literal, resonant sense, with an intrinsically nonsymmetric
vacuum field whose lines all close.
- It says nothing about transverse QS (finite C) on one torus, which this class excludes near revolution.
- A transverse example needs ι ≠ 0, and then nested tori up to the axis are no longer automatic (S5's lanes 5 and 10).

**If it fails.** We learn an obstruction to resonant QA vacuum tori near revolution in this class. Together with X72 §5,
that means no single-leaf QS of either kind there.

## Angle

S5's: move the Neumann boundary within the reflection class. Begin with the even-in-z kernel at n = 2 and the modes it
generates (multiples of 2). The route is yours.

X140 studies vacuum shells and X142 studies two QS traces with the same operator W_n on two curves.

## Setup

Astra (Codex, gpt-6.3-astra), effort xhigh. Cores 4-7, 3 GB locally; the cluster is available. Time limit 4 h.

## Reading

- `OPEN_QUESTIONS.md` §2 and Notation (the definition).
- `rounds/R21/strategy/strategy.tex`: §1.1 (surface Boozer coordinates, "Record two verdicts in the resonant case")
  and the section "An intrinsically nonsymmetric vacuum search" (l. 668-780).
- Plunk and Helander 2018: §3.2 and Appendix F.
- `swarm/X72/lane/result.md` §5 (the reflection class and the period function).
- `swarm/X141/brief/` (the first test).

Started 2026-12-12 15:09 workstation time. Finish by 19:09.
