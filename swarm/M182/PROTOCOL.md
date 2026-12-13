# M182 validation protocol (frozen before any outcome on new data)

Written 2026-12-13 13:20–13:35 EST, committed before any score, QS objective or drift was computed on the inputs
below. Up to this point I had read only the file metadata: period count, surface count, mode box, symmetry flag,
three iota values, beta and size (`NOTES.md`, 13:12). Changes after the commit go into `PROTOCOL_CHANGES.md` with
time and reason. Exploration outside this protocol is labelled **post hoc** in `result.md`.

## 0. Object under test (frozen)

- Score: response (7) of `swarm/X166/response.md` as implemented in `swarm/X166/metric.py` **at commit `71e6ad3`**.
  An exact copy is in `frozen/metric.py`, with its sha256 in `frozen/SHA256`. Call: `build(from_real(rows), iota, N,
  band, pitch_nodes=128, bounce_nodes=512)`; value $D_{\rm lin}^2$ = `cost_gradient(c)[0]`; kernel frozen at the
  unperturbed surface of each configuration and reused for perturbed coefficient vectors (as in `use.md`).
- Input conventions (frozen, `use.md` §Inputs): rows `[m, n, C, S]` for $C\cos(m\theta-n\phi)+S\sin(m\theta-n\phi)$
  with $n$ in full-turn units, once per real wave, including `[0,0,B00,0]`; Boozer angles and iota from the same file;
  target $M=1$, signed $N$.
- Guards: the frozen code refuses some inputs. (a) If `build` refuses because of the *sufficient* well guard only,
  and my direct topology check (§3) finds exactly one simple well per cell for the whole band, I also report the
  frozen formula evaluated with the guard disabled, labelled **guard-bypassed**. (b) Any other refusal (first
  harmonic dominance, resonance, well) makes the score **inapplicable** for that item. Applicability rates are a
  result. In decisions, an inapplicable item is excluded from every metric's decision, not only the score's.

## 1. Data and ancestry

Inputs: `scratch/public/` (not in git; sha256, revision-pinned URLs and fetch record in `scratch/public/inputs.txt`
and `INBOX.md`). Development data of X166: the M13/L1 Neumann source fits QA0, QH0 and their descendants B2, W15,
W075, W0375, H1, QW and paths A–D. QA0 and QH0 are fits to the boundaries of the Landreman–Paul (2022) precise QA
and QH. Hence:

| Set | Configuration (file) | Type | Ancestry vs development data |
|---|---|---|---|
| **F (fresh)** | NCSX li383 (`boozmn_li383_1.4m_manySurfs.nc`) | QA, nfp 3, finite beta, stell. sym. | none known |
| F | LSP19 §5.3 (`boozmn_LandremanSenguptaPlunk_section5p3.nc`) | QA, nfp 3, no stell. sym. (near-axis design) | none known |
| F | QA_asym (`boozmn_50_surfs_QA_asym_sims_booz_20.nc`) | QA, nfp 3, no stell. sym. | none known; origin per DESC test file, unverified |
| F | HSX (`wout_hsx.nc`, own Boozer transform) | QH, nfp 4 | none known |
| F | QH beta 5% (`wout_20220102-01-053-003_QH_..._beta0p05_...nc`, own transform) | QH, nfp 4, finite beta, bootstrap-consistent | same design school as LP2022; separate optimization; flagged |
| F2 (fresh, secondary) | LS19 §5.4 B2 A80 (`wout_LandremanSengupta2019_section5.4_B2_A80_reference.nc`) | QH, nfp 4, aspect 80 | none known; only if time |
| **A (ancestry control)** | LP precise QA (`boozmn_128_surfs_precise_QA_sims_booz_25.nc`) | QA, nfp 2 | **shared**: QA0 is a source fit to its boundary |
| check only | `wout_ncsx.nc` | transform validation against the li383 boozmn if it is the same equilibrium | — |

Set A is reported separately and never pooled with F. The three LP2021 wout files are not used (shared ancestry,
nothing new beyond A).

**Own Boozer transform** (for wout inputs): standard VMEC→Boozer map from $\lambda$ and the covariant $B_u,B_v$
harmonics on the half grid. Accept only if (i) the Boozer series reproduces $|B|$ at the mapped VMEC grid points to
relative RMS $<10^{-4}$, and (ii) where an equilibrium exists in both forms, its leading off-line harmonics agree with
booz_xform to 2% relative or $10^{-5}B_{00}$. A configuration that fails is excluded, and the exclusion is reported.

**Target helicity**: QA $N=0$; QH $N=\pm$nfp, sign from the largest $|b_{1,n}|$. $w=\iota-N$.

## 2. Radii, bands, perturbation model

- Surfaces: nearest available surface to training $S_T=\{0.2,0.5,0.8\}$ and held-out $S_H=\{0.1,0.35,0.65,0.95\}$
  in normalized toroidal flux $s$. Actual $s$ values are reported. (X166 trained at .25,.60,.90 and held .185, .41,
  .74, .98 on other fields.)
- Bands in fractional turning-strength height $q$ of the projected well (`response.md` §1): design $[0.15,0.85]$
  (X166's frozen band); excluded pieces $[0.05,0.15]$ and $[0.85,0.95]$; wider band = union $[0.05,0.95]$. Mean
  squares of pieces add.
- Perturbations ("new perturbations of fresh families", always labelled as such, never equilibrium-consistent): for
  off-line waves only, $\delta b_{mn}(s)=x_{mn}\,b_{mn}(s)$ with one real multiplier per wave, the same at every
  radius (preserves each wave's radial profile, phase and stellarator symmetry). Target-line waves, $B_{00}$ and
  iota are unchanged. Budget norm: $\|\delta\|_T^2=\sum_{s\in S_T}\sum_{\rm off}\tfrac12(\delta C^2+\delta S^2)/B_{00}^2$
  against $\|b_{\rm off}\|_T^2$ defined the same way.

## 3. Truth: direct local drift (own code, independent of X166's)

$D_b$ = band contribution to the RMS bounce-averaged radial drift in the isotropic shell ensemble, same physical
definition as `response.md` (5) and `drift.md` §1–2, rederived in `NOTES.md`. Own implementation: exact evaluation
of the full Fourier series along lines (no interpolation), crossings bracketed on a uniform $t$ grid and refined by
safeguarded Newton/bisection, simple-well check (exactly one crossing on each side of the well in the cell for
every line label and level, else the item is **excluded** for that band), Gauss–Legendre in $\tau$ for
$t=\text{mid}-\text{half}\cos\tau$, Gauss–Legendre in $q$ per band piece, uniform line labels over one period.
Primary $\partial_u J$: the derivative formula $C_b$; check: FFT derivative of $J$ in the label. Two grids
(labels per period, $q$ nodes per piece, $\tau$ nodes, bracketing samples): base (64, 16, 48, 512), refined (128, 32,
96, 2048). Conditional RMS $D_b/\sqrt{P_b}$ is also reported. The truth is never the score or a QS objective.

## 4. Metrics compared (each on $S_T$, equal weights on squares, design band where a band applies)

- **R**: frozen $D_{\rm lin}$ (RMS over $S_T$).
- **Q1** (usual QS objective, Boozer form): off-line flat RMS of $b/B_{00}$.
- **E** (usual QS objective, two-term form): $E^2=\langle (Kb)^2/b^4\rangle/\langle b^{-2}\rangle$ with
  $K=N\partial_\theta+\partial_\phi$ and flat angle means; this is the Landreman–Paul two-term residual
  $\propto B^{-1}(N\partial_\theta+\partial_\phi)B$ in Boozer coordinates with the Boozer volume weight.
- Cross-configuration ranking only: Q1/|w| and E/|w| as transform-aware baselines.
- Diagnostics (not competitors): $S_{1/2}$ of `response.md` (8); frozen score with cross terms dropped if cheap.

## 5. Tasks, decision rules and failure criteria

**T0 fidelity.** On every F surface in $S_T\cup S_H$, design band: $D_{\rm lin}/D_b$. *Failure*: $|D_{\rm lin}/D_b-1|>0.2$
on more than a third of the applicable F items. Also an $\epsilon$-scaling check ($\epsilon=1,1/4,1/16$ on the
off-line part) on one surface per F configuration.

**T1 ranking across configurations.** Items: F configurations × $S_T$ surfaces (design band) and × $S_H$. Pairwise
order agreement of each metric with direct $D_b$. *Score better* if its agreement exceeds that of every baseline
including the transform-aware ones. Noted confounder: $D_b$ carries the $1/w$ factor and units of flux per
$m v^2/e$; Q1, E do not.

**T2 selection at matched budget.** Per F configuration: 4 pools × 12 candidates, each the base plus a perturbation
with $x\sim$ iid $N(0,1)$ per wave, rescaled to $\|\delta\|_T=0.5\|b_{\rm off}\|_T$ (seed 182000+10·config+pool).
Each metric (R, Q1, E) picks its minimum on $S_T$. Regret = direct value of the pick over the best direct value in
the pool minus one, for: (a) $D_b$ RMS on $S_T$, design band; (b) **primary**: $D_b$ RMS on $S_H$, design band;
(c) $S_H$, wider band; (d) $S_H$, excluded pieces only. Random choice (mean over the pool) is reported as a floor.
*Score improves selection* iff its median primary regret over all F pools is below both Q1's and E's **and** it has
strictly lower primary regret than the better of Q1/E in a majority of pools where they differ. Otherwise, a
failure.

**T3 constrained optimization at matched budget.** Per F configuration, a random 24-dimensional subspace of
multiplier space (iid Gaussian directions, seed 183000+config). One step: minimize the quadratic model of each
objective over that subspace intersected with $\|\delta\|_T\le\rho\|b_{\rm off}\|_T$, $\rho\in\{0.25,0.5\}$ (exact
trust-region subproblem). Objectives: Q1² (exact quadratic), E² with denominators frozen at the base field,
$D_{\rm lin}^2$ with frozen kernels, joint $D_{\rm lin}^2/D_{{\rm lin},0}^2+E^2/E_0^2$. No line search and no
reoptimization after evaluation. Evaluate the step directly on $S_T$ and $S_H$, design and wider band, and its
nonlinear Q1 and E. *Score improves optimization* iff its step gives lower held-out ($S_H$, design band) direct
$D_b$ than both the Q1 and E steps in a majority of (configuration, $\rho$) cases **and** its held-out wider-band
$D_b$ is not more than 10% above the better baseline's in those cases. Otherwise, a failure.

**Ties and resolution.** Every reported decision is recomputed on the refined grid for at least one pool per F
configuration (T2) and all T3 steps. Two direct values whose relative difference is below twice the observed
base-to-refined change for that item count as tied.

**Not claimed** whatever the outcome: particle losses, transport, finite orbit width, electric drift, stability.
The perturbation model is not a physical design family; equilibrium-consistent families are not available in
this lane (no equilibrium solver).

**Cost.** Wall time of each metric per surface evaluation and of one direct $D_b$ evaluation.
