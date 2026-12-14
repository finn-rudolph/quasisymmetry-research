# M187: Spatial analyticity through the axis in the X144 and X148 single-surface examples

## Problem

R24 asks what exact QS on finitely many flux surfaces forces in a **real-analytic** MHD equilibrium
([aim](../../rounds/R24/aim.md)). "Real analytic" means that the field B is real analytic as a function of
Cartesian x on a neighbourhood of the closed solid torus, including the magnetic axis. The nested filling ψ need only be
smooth.

Every accepted single-surface example with a **transverse** (non-resonant, Mι−N≠0) QS torus is proved only
C^∞:

| fact | example | helicity, transform | pressure |
|---|---|---|---|
| [a808ac75] | X144, first construction (`swarm/X144/transverse.md`) | QH (1,2m), ι=m | 0, force-free with nonconstant λ |
| [987793c5] | X144, phase construction (`swarm/X144/phase.md`) | QH (4,5m), ι=m | 0 |
| [d4dd018b] | X148 (`swarm/X148/pressure.md`, `helical.md`) | QA (1,0) and QH (1,2m), ι=m | active, ∇p≠0 off the axis |

The only analytic single-surface example is X141's resonant QA vacuum, with ι=0 [99f4cd15].

**Question.** For a fixed, sufficiently large m (you may raise the threshold), is the field of [a808ac75] real analytic
on a neighbourhood of its closed solid torus, including the axis? Answer the same question for X148's QH field
[d4dd018b], and then for the other constructions if the argument carries over. Either prove analyticity or locate a genuine
obstruction.

**Priority.** One complete transverse QH example comes first. If the arguments for the force-free and the pressure
case diverge, finish X144 (1,2m) before X148 QH. Shear is X170's question and is not part of this lane. M188 looks for a
transverse torus in vacuum, where analyticity is automatic.

## What counts

- **Counts:** B(x), and for X148 also p(x), real analytic in Cartesian x on a neighbourhood of the closed tube.
- **Does not count:** analyticity in the two angles on a strip. Trajectories of *every* smooth equilibrium are
  analytic in magnetic time in the interior [6102a54e], so time analyticity is no evidence of spatial analyticity.
- **Does not count:** analyticity of a particular label chart. X144's mean gauge `transverse.md` (4) contains the
  smooth cutoff ζ(r), so its labels are not analytic even if B is. X148's gauge `pressure.md` (5) uses a harmonic
  extension and is analytic.
- **Does not count:** analyticity in the parameters m, σ, κ, u, γ, β.
- **Not required:** analyticity of ψ, of the flux spacing (X144 §5 realizes it with a cutoff flow) or of the Boozer
  angles.

A remark you may use or discard: B is analytic exactly when some relabeling of the orbit disk and of the time origin,
y ↦ φ(y) and t ↦ t+c(y), makes the immersion X(y,t) jointly analytic on a neighbourhood of D̄×S¹, with y Cartesian.
In the force-free case the field V=X_τ is B/|B|². In the pressure case it is a(S)B/|B|². Its flow has period 2π, and
the image of the core y=0 is the axis.

## What is known

1. **The constructions.** Each example is an immersion X(y,t) of disk × circle. The bulk equations say that the disk
   data μ and b do not depend on time:
   - X144: `transverse.md` (1), (3), (4); the linearization is (7), ACCEPTED (REVIEW verdict 1).
   - X148: `pressure.md` (1), (3), (5); the pressure profile a(S)=(1+2S/d²)^{γ/4} is analytic for S>−d²/2; the
     independent linearization is in `X148/review/audit.md` §1.

   The solutions are C^∞ through the core and analytic in the angles on a strip. The constants are C_{j,ν} with no
   control in j (`X144/spin-iteration.md` 49–53, `X148/pressure.md` 13).

   On the closed tube B is not proved analytic anywhere.
2. **Analyticity near the leaf (brief writer's reading, internally checked, to be confirmed).** The radial
   continuation in `X144/collar.md` §2 (used in `transverse.md` §4 with ζ=1 there) and in `X148/pressure-collar.md`
   §3 (audit §2) is a power series in r−1 that converges in a Banach algebra of functions holomorphic on angular strips.
   It agrees with the disk solution on an inner collar. So X is jointly analytic in (r,s,t) on a two-sided collar
   of r=1. Since its Jacobian is positive, B is analytic on a physical neighbourhood of the selected QS torus. The
   graph records only smoothness. The open part is the inner disk, including the core, where the QS trace plays no role.
3. **First test: characteristic structure of the bulk equations.** Exact; script `brief/symbol_check.py`, output
   `brief/symbol_check.txt`. The map X ↦ (μ,b₁,b₂) has principal symbol determinant
   −(det(V,X₁,X₂)/h²)·n·|K|² at every first jet. Here K is the physical covector ξ·dy+n dt.
   - **Characteristic set.** The only real characteristic covectors are n=K(V)=0, those annihilating the field
     direction, with multiplicity one. The kernel at n=0 is a tangential relabeling direction.
   - **Reduced form.** In the variables (η,v) of X144 (7), substituting v=Tw leaves the scalar symbol
     ζᵀg⁻¹ζ+κn² with ζ=ξ−κnb. This is the symbol of −D·g⁻¹D−κT² on (y,t).
   - **Gauge block.** At the seed the mean block of the gauge (4) is algebraic in y, with determinant 1.

   For X148, the pressure part of b̃ enters `pressure.md` (9) only at order zero. By reading, without re-derivation,
   it also couples derivatives of the mean ΠδF into the oscillating rows with coefficient P=O(u).
4. **Elliptic criteria (standard).**
   - **Force-free:** curl B=λB and div B=0 give −ΔB=∇λ×B+λ²B, so B is analytic iff λ=J·B/B² is analytic. In X144,
     λ=m e^{−μ}curl_y b, a function on the orbit disk.
   - **With pressure:** curl B=σB+B×∇p/B² with div B=0 is a first-order elliptic system, so B is analytic iff p and
     σ are.
5. **Why it matters.** In analytic fillings, a QS shell, or infinitely many QS tori in a compact set, force a rotation
   [da88e81d], [90812a34]. A single transverse torus in an analytic field would show that these results are sharp at one
   torus.

## What is wanted

A written proof, with every analytic estimate stated with its constants' dependence, of:

> For all sufficiently large m, the field of [a808ac75] is real analytic on a neighbourhood of the closed solid torus,
> including the axis.

Add the same statement for [d4dd018b] QH (with p analytic), and for [987793c5] and X148 QA if they follow. Say
explicitly what is *not* claimed: labels, ψ, Boozer angles, parameter dependence. Field-only asymmetry, nesting and QS
of the selected torus are unchanged, because the field is the same.

**If it works.**
- **What it gives.** Question 2 has a positive answer for real-analytic fields with transverse QH, force-free and, if
  X148 is covered, with active pressure. No symmetry follows from one QS torus in the analytic category.
- **What stays open.** Every such example has all lines closed, ι≡m and zero shear. In an analytic filling, R24 can
  still find restrictions only where the examples do not reach: nonzero shear at an isolated QS torus (X170,
  [6b43c62c]), a transform that is not constant or field lines that do not all close, and two or more isolated QS tori
  (X169).

**If it fails.** Say where: in the mean (orbit-label) sector, in a nonlocal term, at the core, or because B is genuinely
non-analytic. In that case transverse QH in the analytic category remains open from this side, and M188's vacuum route is
the alternative. Even a partial result is useful if it is stated precisely, for example analyticity near the leaf
(item 2) or analyticity off a closed set.

## Angle

The setup is to audit and, if needed, strengthen. Settle first what the accepted proofs already give (item 2), then
close the interior. The route is yours: an a-posteriori regularity theorem for smooth solutions of the bulk equations in
an analytic gauge, a construction run in analytic norms, or something else. Keep the physical field separate from its
coordinates throughout.

## Setup

- Repository lane, Claude Opus 5.5 at xhigh effort, cores 8–11, 4 h from launch.
- Local runs through `SW_MEM_GB=1 swarm/sw run M187 ...` (1 GB cap). The cluster is available.
- Expected work: analysis, with small symbolic checks only.

## Reading

- `OPEN_QUESTIONS.md`, Notation and Question 2.
- X144:
  - `swarm/X144/transverse.md` §§1, 2 and 4;
  - `collar.md`;
  - `spin-iteration.md`;
  - `REVIEW.md` verdicts 1–4.
- X148:
  - `swarm/X148/pressure.md` §§1–3;
  - `pressure-collar.md` §3;
  - `review/audit.md` §§1–2.
- `rounds/R22/strategy/strategy.tex`, subsection "Interior analyticity in magnetic time" (div-curl majorant with radius
  loss, [6102a54e]).
- `swarm/M187/brief/symbol_check.py` and `symbol_check.txt`.

ORCH: Treat the suggested reparametrization equivalence and collar analyticity as proposals to verify if used. The target concerns the field on the filled tube, allowing a smaller outer boundary beyond the selected torus.

Started 2026-12-13 20:52 workstation time. Finish by 2026-12-14 00:52.
