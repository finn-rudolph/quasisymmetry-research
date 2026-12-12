# X143 brief notes (brief writer, Claude Opus 5.5, 12 Dec 2026)

Problem as given: S5's lane 5 (`rounds/R21/strategy/strategy.tex`, Sec. 8.3 "Changing the physical inputs of the
analytic series", Sec. 8.4, lane item 5). Change the harmonic data of the de Lacy–Sato series (dLS, arXiv:2611.16688)
so that one pressure torus becomes exactly QS in an equilibrium whose field is not axisymmetric (Question 2, maybe 2.b).
Setup chosen: Astra xhigh, cores 12-15, 3 GB, cluster available, 4 h.

**Recommendation: do not launch lane 5 as posed (no BRIEF.md).** Near the symmetric member, the first test shows that
the harmonic data alone cannot carry a QS torus at first order. Adding the freedoms that dLS keep fixed yields a formal
first-order kernel, but its Taylor series diverges. An alternative lane is proposed at the end.

## Closest earlier work

- **dLS itself.** It is not in `refs/` and nowhere in the repository (the source was read from arXiv).
  - Reduced system: B = ∂_θX, J = 1, F_i = ∂_i p.
  - Recursion: Definition 2.2. At each degree N ≥ 2 the free data are a harmonic datum H_N. The axis X0 = e1 (a
    circle) and X1 (ι = 2, all lines closed) are fixed.
  - Convergence is proved only for their example (H_2 = ε g(θ)…, H_N = 0 for N ≥ 3), uniformly in ε ∈ [0,1]. At ε = 0
    the member is axisymmetric.
- **M45** (`swarm/M45/result.md`; [4db99d57] ACCEPTED, [1b4e9340]). The linearised one-torus system at axisymmetric
  tori, per toroidal mode. It found exceptional tori (codimension one under up-down symmetry), and none survived second
  order. That problem is different: it imposes QS on the first neighbourhood and has no filling to the axis.
- **S5 Sec. 8.3–8.4 and its "winding refinement"** (Sec. 5.3): unrefereed.

## What is new

- A family whose field is itself nonsymmetric, with pressure, a regular axis and closed lines (no small divisors).
- For it, the question whether a single torus can be QS reduces to one linear problem per toroidal mode.

## First test (scripts and outputs: `swarm/X143/brief/`; all float64, internally checked, CLAIM level)

1. **Independent implementation of the dLS recursion** (`dls_lin.py`). It works in "sector" form: e^{iκθ} ζ^j ζ̄^k,
   with ζ = a1 + i a2 and κ the toroidal mode. Output `out_check.txt`.
   - It reproduces the paper's p2 = −2|y|² and p3 = (7/6)ε² y2|y|² exactly.
   - The reduced equations hold to 1e-13 through degree 5 (ε to second order).
   - It confirms S5's formulas: F = |B|² = 1 − 2a1 + O(r²), and the ε-linear degree-2 part −ε g Re ζ². This gives the
     nonzero odd and ninth harmonic, so the dLS example fails QS at small radii.
   - It confirms S5's δF_N = −2δw_1 at the first changed degree.
   - It confirms that mode k of g_N first reaches label frequency N and time frequency 2N + k.
2. **Reduction of the QS condition** (derived here from S5's eq. (phase) and the parity of the sectors).
   - At the ε = 0 member, on the torus |y| = r0, in an odd sector κ, first-order QS is exactly δF^(κ) ≡ 0 on the
     circle.
   - Torus motion, line-label normalisation, time-origin shifts and the phase V all live in even sectors.
   - The resonant (parallel) case is excluded on pressure tori; S5 Sec. 1.2 argues this, and I checked it.
3. **S5's lane as posed (harmonic data only).** Measured in sector κ = 3:
   - The datum at degree N reaches poloidal rows ±N at degree N (diagonal −2).
   - Rows n = −1, 0, 1 are reached only at higher degree (N + 1 to N + 3 for N ≤ 6, `out_lin_k3.txt`), i.e. at
     relative order r0 or above. At leading order they are unmatched.
   - So, per toroidal mode, the data are short by three complex conditions; these are exactly what the fixed axis and
     X1 would supply.
   - The square block (rows |n| ≥ 2) has no kernel at small r0. **Result: no first-order kernel.** Near the
     axisymmetric member, no QS torus bifurcates within the family S5 proposed.
4. **Extended class: axis X0 and X1 perturbed too.**
   - There are 9 unknowns per sector and 4 degree-0 equations ([J]_0, [F_a1]_0, [F_a2]_0, [W]_0), leaving 5 free
     directions. All 5 extend through the recursion. This needs a two-pass step, since δX0 and δX1 multiply the
     reference X_N. Reduced-equation residuals: 1.5e-11 at D = 12 (`out_lin_k3.txt`), growing to 1e-6 at D = 24 with
     the size of the coefficients.
   - Formal kernel: dimension 2 per sector at every r0 tested (B_eff has rank 3).
   - Control, κ = 1: the 2-dim kernel is exactly the rigid motions, with harmonic data ≈ 1e-18 (`out_kernel_k1.txt`).
     This supports the count "+2 per sector"; compare the two complex amplitudes per toroidal harmonic of Plunk–Helander.
   - In κ = 3 the formal kernel **diverges factorially**:
     - Its own Taylor coefficients |δX_d| have ratios 26, 30, 33, …, 103 for d = 4…23, rising by about 3.6 per degree
       (`out_taylor_k3.txt`, r0 = 0.02, D = 24).
     - The cause is a derivative loss in the trace map: first sub-diagonal ≈ 8N + 18, against diagonal 2
       (`out_subdiag_k3.txt`). For κ = 7 it is about 83 at N = 2, with increments approaching 7.5
       (`out_subdiag_k7.txt`); for κ = 15 it is about 243 at N = 2 (`out_subdiag_k15.txt`).
     - The harmonic data carry two growing modes, one for the +N and one for the −N sequence. One combination cancels
       the + mode, but the − mode remains. The per-sign tail measure σ2/σ1 ≈ 0.136–0.139 is flat on r0 = 0.02–0.04
       (`out_stokes_k3.txt`).
     - **So no analytic first-order kernel was found there.** For r0 ≥ 0.05, float64 at D ≤ 26 is too ill-conditioned
       to decide.
   - Low-N values agree across D = 12…26. The restricted square block's least singular value falls with D
     (0.59, 0.25, 0.06 at r0 = 0.02 for D = 12, 16, 20): an unbounded inverse.
   - The responses themselves converge with radius ≈ 0.5 in |y| (`out_radius.txt`).

Heuristic picture (to be proved, not proved):
- On analytic data, the extended problem has index 0 per sector: formal +2, minus 2 Stokes conditions from the
  derivative loss.
- So an analytic kernel exists only at "exceptional radii", where a 2×2 Stokes determinant Δ_κ(r0) vanishes. This is
  M45's situation, transplanted to the actual Question-2 problem.
- The restricted (dLS-data-only) problem has index −5 per sector.

## Likely failure point

- **For lane 5 as posed:** the first order. The three unmatched rows per mode and the derivative loss make it
  overdetermined.
- **Far from the symmetric member** (e.g. around dLS ε = 1) there is no starting point and no convergence handle.
  S5's own warning ("inverting a coefficient of size r0^N") understates the problem: the loss is factorial (Gevrey),
  not geometric.
- **For 2.b:** a second trace adds a full function per mode and is hopeless in this class (S5 says the same).

## If lane 5 succeeded, where could a counterexample still live?

The lane does not succeed perturbatively. Examples could still live:
- at exceptional radii of the extended closed-line class (κ = 3 tested only for r0 ≤ 0.04);
- in non-analytic, smooth closed-line equilibria (the formal kernel is Gevrey-1);
- in sheared or irrational equilibria;
- far from symmetry.

## Remarks for the user and the orchestrator

- **Discrete symmetry.** S5 advises "try even k first". Data with only even toroidal modes give a field invariant under
  the rotation by π about the vertical axis. OPEN_QUESTIONS Sec. 2 says "no rotation about a fixed line preserves B".
  Read literally, that excludes discrete rotations too; PROBLEM_STATEMENT condition 4 excludes only continuous
  symmetry. Which is meant?
- **A false lead, corrected.** At ε = 0 the computed F and p truncate: F = 1 − 2a1 + 4a1² and p = −2|y|² through degree
  16, numerically. But X itself does not truncate: X0 + X1 + X2 alone has J − 1 ≠ 0 at degree 2.
- **Missing reference.** arXiv:2611.16688 is not in `refs/`. Any follow-up needs Definition 2.2, Lemma 2.1 and
  Appendix A.

## Proposed alternative lane (in place of X143 as posed)

**Exceptional radii for one QS torus near the axisymmetric closed-line equilibrium.**

- **Problem.** In the dLS closed-line class (reduced system B = ∂_θX, J = 1, F_i = ∂_i p, ι = 2), linearise at the
  ε = 0 member in toroidal sector κ, with all data free:
  - the axis X0 and X1, subject to the four degree-0 equations;
  - H_N for N ≥ 2;
  - gauge removed.

  Ask whether some r0 admits a nonzero first-order perturbation that is *analytic up to the axis* and keeps the torus
  |y| = r0 QS. For odd κ this means δF^(κ) ≡ 0 on the circle; for even κ, S5's eq. (phase), including the moving torus
  and A + vF = const.
- **Wanted, in order:**
  1. An independent rederivation of the derivative loss (leading symbol of the trace map), and of why there are two
     growing modes per sector.
  2. The Stokes determinant Δ_κ(r0) in high precision (arb/mpmath), for κ = 2…6 and r0 in (0, about 0.4): zeros or
     not.
  3. At a zero: the kernel, a field-only symmetry check, and the second-order obstruction (as in M45).
- **What we learn.** Zeros would give the first candidate radii for an intrinsically nonsymmetric QS torus with pressure
  and a regular axis; a nonlinear step through the Gevrey loss would remain. No zeros would be evidence that no analytic
  QS torus bifurcates from this symmetric closed-line equilibrium, leaving far-from-symmetric, non-analytic or sheared
  fields.
- **Odds.** The odds of an actual example are low. The value is a clean linear picture of the pressure route.
- **Setup.** As chosen for X143: Astra xhigh, cores 12-15, 3 GB, 4 h. No cluster is needed at first.
- **Starting point.** `swarm/X143/brief/dls_lin.py`, `stokes_scan.py`, to be re-derived independently.

## Revision · 12 Dec 2026, after first-test review

**Launch S5 lane 5 as proposed.** This supersedes the recommendation above.
[BRIEF_REVIEW.md](BRIEF_REVIEW.md) records the reruns and the independent coefficient
calculation. The published example fails near the axis, and the first subdiagonal grows
linearly in the odd sectors. The finite tests establish neither factorial divergence nor
absence of an analytic kernel at a chosen radius. Question 2 permits discrete rotations.

The open test is the even-frequency pressure trace, including the moving contour,
normalized label and both phase equations. The revised brief keeps the axis and $X_1$
fixed and restores S5's exact two-frequency calculation. The likely difficulty is
controlling higher degrees at one selected radius. A proof for a specified class would
narrow the search even if other modes or isolated radii survive. A physical kernel would
give a direction to continue. The proposed enlarged class can wait.
