# X21 second referee: round 4, X15–X20

15 November 2026. **The central theorem statements are ACCEPTED with their
written hypotheses. No substantive proof error was found.** Independent
Cartesian assembly reproduces every key rank requested in the mission at new
primes. The report's shortened wording has two literal scope errors and one
missing hypothesis, detailed below. They do not invalidate the source theorems.

This audit concerns the files accepted in the X15–X20 sections of
`swarm/ORCH/referee_round3.md`, plus X16 Theorems 5 and 9. It does not audit
later X22 work. All new files and computations are inside `swarm/X21/`.
No network, packages, or changes to source/report/other-lane files were used.

## 1. Statement-by-statement verdicts

The three companion reviews contain the line-by-line rederivations; this table
records the final combined verdict, including the independent arithmetic.

| Statement | Verdict | Exact scope / evidence |
|---|---|---|
| X15 symmetric geometry: `dim Sym_m=2m+6`, analytic extension, embedded magnetic image | ACCEPTED | Local real analytic geometry, nonzero K at the base; invariant-rank-two for magnetic recovery. Fixed-K quotient equation is elliptic and its finite Cauchy jets extend. |
| X15 `N_L={Z_L jets with symmetric (L-2)-projection}`, dimension `3L+14` | ACCEPTED | `L>=6`, on U. Complete symbol compatibility, transfer rank `L-3`, seven intermediate and `L+5` top parameters. It is the entire stated set, not a selected zero subfamily. |
| X15 regular-rank theorem and actual/formal germ corollaries | ACCEPTED | Rank `n_L-(3L+14)`; local embedded zero family supplies the upper bound and nonlinear IFT. Formal conclusion uses analytic ideal membership, not real zero-set equality alone. |
| X15 regular ranks at three seeds, stages 9/10/11 | ACCEPTED, independently reproduced | New p40009 gives `553/736/954` at rotation, translation, and generic rotation; explicit nonzero minors saved. |
| X15 obstruction derivative rank 12, five normal tails | ACCEPTED | `41-(44-15)=12`; normal kernel dimension five. This follows from the full extension exact sequence. |
| X15 exact nonsymmetric finite-tail branch, no stage-11 extension | ACCEPTED, independently reproduced over Q | Own sparse polynomial calculation verifies every stage-10 amplitude coefficient, `G0=-2,W0=-24`, next obstruction `-20160*t`, and magnetic-symmetry obstruction `-9`. |
| X15 linear strain/mode reduction | ACCEPTED | Includes generalized zero modes; only the ordinary zero mode has unchanged witness. |
| X17 inverse-Gaussian and ten-parameter translation exceptions | ACCEPTED | Explicit analytic all-order mode on U, nonzero low strain; every regular-rank criterion fails. Ten parameters are recovered from low jets, not merely counted. |
| X17 specified Gaussian mode's second-order obstruction | ACCEPTED | Stage-9 `552/553` certificate reviewed; stage-10 independent `735/736` pure forcing check. |
| X17 persistent 30-dimensional D (`tail30.md`) | ACCEPTED | Ten-parameter exceptional base, five stream-plus-A intermediate tails, fifteen top tails. The extra kernel persists at every finite-tail point after exact corrections. |
| X17 S5 division theorem; Gaussian nonlinear/formal rigidity | ACCEPTED, key ranks independently reproduced | New p40009: `735/749/750`. D supplies the upper bounds; divided equations have rank15 on the 45-manifold. Includes every contact order. |
| X17 conditional family theorem and 31 certified examples | ACCEPTED as stated | Geometry and certificate logic reviewed. The 31-case archive was not individually rerun; this is not a classification of all translation exceptions. |
| X17 finite type and complete strain spaces at its two seeds | ACCEPTED | Degree-2/3/6 regular-sequence argument gives order9 finite type and injectivity at eight-jets; exact finite-stage ranks and displayed modes determine full spaces. |
| X17 rotational quadratic obstruction | ACCEPTED | All six normal quadratic monomials independent modulo the union of all symmetric mixed corrections; independent stage-11 assembly confirms the quotient dimensions. Only transverse first variations are excluded by this step. |
| X18 symmetric MHS representation, `dim Sym_m=4m+5`, sections and embedding | ACCEPTED | Actual analytic symmetric-germ jet image, regular pressure. Includes `u=a(p)K`; the smaller literal-Killing locus has dimension `3m+6`. |
| X18 transfer rank `L-3` and exact `dim N_L=5L+13` | ACCEPTED | Real symmetric second jets under H: `dp0!=0,C0!=0,G0!=0,dF wedge dG!=0`. Scaling term cancels by the symbol equation. Nine intermediate and `L+7` top parameters. M19's complete symbol theorem applies. |
| X18 regular-rank nonlinear, smooth, formal rigidity | ACCEPTED | The Killing field is `K=u/a(p)`, with `a'/a=(C'-D)/C`. Spatial recentering also translates profile arguments. No assertion at pressure-critical or C0=0 strata. |
| X18 four regular seeds, stages 9/10/11 | ACCEPTED, independently reproduced | New p40009: `673/901/1174`, at rotation, two distinct screws and flux-scaled translation. |
| X18 earliest possible stage9 and obstruction derivative counts | ACCEPTED | Syzygy dimension bound concerns this rank criterion, not all possible rigidity methods. |
| X19 invariant angular classification and new `k^2=1/11` mode | ACCEPTED | In angular family `Ck!=0`, invariant extra modes exactly at `k^2=1,1/11`; finite-type/Jordan argument makes the spectral reduction complete in that invariant sector. |
| X19 B1–B3: directional division, persistent D, triple-kernel stratum | ACCEPTED | Incidence-manifold hypothesis and stacked, rather than union, mixed rank are essential. B1 covers arbitrary-contact actual sequences and one-parameter formal arcs in covered charts. |
| X19 B4: three real deficient normal directions at stage11 | ACCEPTED, polynomial certificate independently reproduced | New p100019 Hilbert bound plus exact-Q candidate reductions and 25 independently recomputed minors. Fresh p40009 Cartesian assembly checks the original seed, all three exceptional directions, and a generic direction. |
| X19 B5: only log/P2 can lead analytic spatial parameter families | ACCEPTED | Joint spatial/parameter analyticity, or formal parameter series with analytic spatial coefficients on one common neighborhood. This is stronger in scope of direction, weaker in category, than B4. |
| X19 resonance nonlinear/formal rigidity at certified seed and neighborhood | ACCEPTED, independently reproduced | New split prime40031: `953/973/974`, k=14676, `11k^2=1`. Persistent D has dimension27, so the divided zero set closes. Both real embeddings follow. |
| X19 full-angle averaging statements | ACCEPTED | Single-valued witness, full angular cylinder, constant potential monodromy and stated analytic-family assumptions; unavailable for unrestricted local germs. |
| X20 general MHS strain reduction and analytic/formal lift | ACCEPTED | `V(B)/Killing` is the full local normalized witness quotient; the proof does not assume vacuum or periodicity. |
| X20 pressure exceptions: rotation and Gaussian translation | ACCEPTED | Explicit exact analytic equilibria and non-Killing all-order infinitesimal modes; regularity guards checked. Translation excludes `mu=0,-1/5`; rotation has hyperboloid pressure surfaces, not tori. |
| X20 invariant pressure-mode classification | ACCEPTED, independently reproduced over Q(h) | Own 20x20 assembly gives rank19, the gradient-coordinate rows and the stated nonvanishing factorized minor on the entire real physical chart. |
| X20 full seven-dimensional mode spaces | ACCEPTED | Stage9 rank672 plus moving-center decomposition makes the mode coefficient constant; formal identities imply convergence of linear modes, not nonlinear B. |
| X20 second-order obstruction at both pressure seeds | ACCEPTED | Exact-Q `900/916/917` evidence reviewed; fresh p40009 assembly with Hessians extracted by exact polynomial interpolation reproduces it. Higher contact remains open in these sources. |
| X20 spherical-surface pressure obstruction and eight deformed examples | ACCEPTED as stated | First is a restricted theorem; eight regular examples remain eight separate certified points. |
| X16 Theorem5 | ACCEPTED | Real m, real k!=0, ordinary spherical patch. Denominator-free invariant ODE identity and oscillatory zeros exclude any witness, including formal germs on U. |
| X16 Theorem9 | ACCEPTED | Connected compact embedded regular flux surface, single-valued flux potential near it, and the stated relative-similarity brackets. Homotheties/spirals or nonzero isometric character exclude it. |

Detailed proofs and source pointers:

- `vacuum_proofs_audit.md`: X15, X17, X16 Theorems5/9, exact tail verification.
- `mhs_proofs_audit.md`: X18, M19 symbol use, X20, independent invariant prolongation.
- `rotation_proofs_audit.md`: X19 B1–B5, resonance, spectra, polynomial certificate.

## 2. What was independently assembled

`independent_ranks.py` implements a new Taylor algebra and a different
monomial/column ordering. Harmonic chi is eliminated by its own Cauchy recursion

    chi_(a,b,c) = -[(a+2)(a+1)chi_(a+2,b,c-2)
                    +(b+2)(b+1)chi_(a,b+2,c-2)]/[c(c-1)].

It directly assembles `div u`, `[u,grad chi]` through degree L-2 and
`u.grad chi-1` through degree L-1. No imported `Stage.residual`,
`Stage.jacobian`, X12 quadratic assembly, or lane Hessian assembly is used.
Only seed coefficient generation is reused; those full residuals and modes
are checked by the new equations.

For MHS it directly assembles the polynomial equations

    F(curl B+D(p)B)+C(p)B+grad p cross B,
    div B, B.grad p,
    (C(p)B+grad p cross B).grad F,

with M19's degree/profile cutoffs and p(0)=0. The own forward dual algebra
differentiates them; Horner composition handles all free profile derivatives.
These are the original rows multiplied by a triangular unit where F0!=0.
On two Jacobian-kernel vectors the additional Hessian terms from that row
operation vanish, so mixed/pure consistency is unchanged.

For X20 the Hessian was **not** imported or obtained from its second-order AD:
the freshly assembled `J(x+t e)` is polynomial of degree at most L+2 in t.
Exact Lagrange interpolation at integer t extracts `H(e,.)`. As a separate
check, interpolation of row values along a random direction at a generic
stage-10 screw seed reproduces the forward derivative (degree bound L+3).

`auxiliary_checks.py` independently handles the original three-mode rotational
seed. Its TN is the zero **strain one-jet** subspace, not just zero base strain.
This distinction is necessary because one of the three modes has zero base
strain. It checks the union of three mixed maps, six pure columns, stacked
mixed quotient rank, and four specified projective directions.

Each large matrix certificate saves a nonzero maximal minor with explicit
rows/columns, determinant residue, and SHA256. Integer products are reduced
before subsequent products; with these primes and matrix dimensions they
remain safely within int64. No floating-point rank tolerance is used.

### Independent rank results

| Source | New prime | L | J | J+mixed | J+mixed+pure |
|---|---:|---:|---:|---:|---:|
| X15, all three regular seeds | 40009 | 9/10/11 | 553/736/954 | — | — |
| X18, all four regular seeds | 40009 | 9/10/11 | 673/901/1174 | — | — |
| X17 Gaussian | 40009 | 10 | 735 | 749 | 750 |
| X19 resonance | 40031 | 11 | 953 | 973 | 974 |
| X20 rotation and translation | 40009 | 10 | 900 | 916 | 917 |

Files: `runs/primary_ranks.json`, `runs/extended_ranks.json`,
`runs/resonance_ranks.json`. Their `.txt` companions record run progress.
The original k=1 data and derivative check are separately in
`runs/original_rotation_ranks.json`, `runs/derivative_check.json` and
`runs/auxiliary_checks.txt`.

The first batch reached the resonance case at p40009 and stopped because
11 is a nonsquare there. This was a rejected prime, before any resonance
rank claim, not evidence against the theorem. The completed separate run
at p40031 resolves that issue. This failure is retained in the log.

## 3. Characteristic-zero justification, not modular extrapolation

A modular nonzero minor proves a lower bound over Q, or over Q(k) at a good
split prime. It never supplies a rational upper bound by itself.

- At regular vacuum/MHS seeds, the exact embedded N supplies the matching
  upper bound. At exceptional seeds it is augmented by the explicitly proved
  extra all-order modes. Thus every quoted J rank is independently exact in
  characteristic zero, not just an observed modular value.
- At the Gaussian, D has dimension30 inside TN44. Differentiate the analytic
  identity `J(z)e(z)=0` along D: `H(e,TD)` lies in im J. The mixed increment
  is at most14, and adding one pure vector at most15. New modular minors
  attain both bounds, proving the exact 749/750 ranks.
- At the resonance the identical argument gives mixed increment at most
  `47-27=20`, augmented at most21. The new 973/974 minors attain these bounds
  over Q(k). A nonzero element of Q(k) remains nonzero under either real
  embedding, so the conclusion covers both signs of k at this seed.
- Tangent bases from modular elimination lift through the nonzero pivot
  minor of `[J; strain]` (or strain one-jet). Its characteristic-zero kernel
  has the same dimension by the proved geometry and explicit modes. Hence
  the modular mixed columns really are reductions of tangent mixed columns.
- The X20 and original k=1 augmented *upper* ranks are from their reviewed
  full exact-rational eliminations. X21's new-prime independent assemblies
  corroborate those, and supply new lower minors; they are not presented as
  fresh independent rational upper-bound proofs. The mission specifically
  required fresh new-prime Cartesian assemblies, which are supplied.

The two ancillary exact checks are stronger than sampled modular values:
the pencil audit recomputes 25 rational polynomial determinants and checks
their candidate reductions over Q, then obtains the correctly directed
Hilbert upper bound at new p100019. The pressure invariant audit constructs
the rational-function prolongation over Q(h) and its nonzero determinant.
See the companion reviews for the proofs turning these computations into
their universal statements.

## 4. The geometric steps that were previously only outlined

The required geometries are valid, not gaps:

1. **Analytic extension is genuine.** Nonvanishing Killing flow produces a
   two-dimensional elliptic quotient equation. Finite Cauchy data extend by
   local analytic CK. Explicit parameter recovery supplies an analytic left
   inverse, so the symmetric-jet images are embedded manifolds.
2. **N is exact and exhaustive.** Two changes at levels L-1 or above first
   interact beyond stage L. Therefore the transfer and final symbol equations
   are exactly affine in the changed data, not just first variations. Their
   constant-rank kernels/right inverses give every allowed extension.
3. **D is persistent.** Normalize an exceptional mode to zero level1 using a
   full symmetric tangent. The stream-plus-A intermediate tails always transfer
   into the same planar-polynomial image, even at strained second jets. Their
   derivative obstruction can be cancelled by a stream correction, then a top
   correction. Higher pairings are beyond the retained stage. This proves the
   extra kernel at every D point and the dimensions30/27, not just at its origin.
4. **Division excludes higher contact where claimed.** On the selected-row
   manifold M, put N={a=0}. Then E=a h. Extra transverse kernels force h=0 on D.
   The mixed/pure ranks make the selected h-zero manifold exactly as large as
   D; their embedded equal-dimensional inclusion is locally open. Thus every
   h-zero has a=0, excluding every off-N zero.
5. **Formal germs have an ideal proof.** In the divided case, a vanishes on
   the smooth selected h-zero graph, so analytic Hadamard division gives
   `a=sum c_j h_j` and `a^2=sum c_j E_j` modulo the selected M equations.
   Substitute formally recentered solution jets into this actual analytic
   identity; the formal-series ring is an integral domain, hence a=0. The
   regular case puts the strain directly in the selected equation ideal.
   Formal recentering in MHS also translates C,D and subtracts p's center value.

For X18 the intrinsic normalized tensor is

    2S_u - ((C'-D)/C)(u tensor dp + dp tensor u).

Its vanishing and the profile ODE give one affine Killing field K=u/a(p).
The result is not the false assertion that u itself is always Killing.

## 5. Corrections needed in the condensed report

These are findings about `reports/quasisymmetry.tex`, not edits made by X21.

### ERROR (literal wording): all first variations

At lines1134–1135 and1146, “every non-zero first variation” / “every first
variation” must read **every nonzero transverse first variation, allowing
arbitrary symmetric tangent additions**. Symmetric variations are integrable.
A direct counterexample in vacuum is the exact family
`chi_e=(1+e)chi0, u_e=u0/(1+e)`, whose first variation is nonzero. In MHS,
spatial translations of any nonconstant seed, with pressure and profile
recentring, likewise give nonzero exact symmetric variations. This is fixed
by restoring the hypothesis already explicit in X17/X20.

### GAP (report scope): three directions versus two

Lines1135–1137 attribute an unrestricted all-contact exclusion with only two
remaining directions to X19. B4 leaves **three** exceptional projective
directions for finite-stage zeros: log, P2, and zero base strain. B5 removes
the last only for jointly analytic spatial/parameter families, or formal
parameter series whose spatial coefficients are analytic on a common
neighborhood. A fixed spatial dilation is not defined on arbitrary
unconverged formal spatial germs. No missing proof of the stronger unrestricted
claim is supplied by X19. Fix the report by separating B4 and B5 with their
categories. This is an immediately fixable exposition gap, not a gap in B1–B5.

### ERROR (literal wording): every homothety forces nonsymmetry

Lines1158–1159 omit the character and U hypotheses. X16 Lemma11 proves
nonsymmetry on U for isometry scaling with nonzero real character, and for
pure multiplicative homogeneity m!=0. It does not prove this for every
homothety/additive/spiral branch. A direct counterexample to the unqualified
sentence is the already accepted degree-zero field
`chi=phi+asinh(z/R), u=partial_phi`, on U: it is dilation-equivariant and
Euclidean-symmetric. Accordingly line1163 should say degree-zero homogeneity
is **excluded as a source of nonsymmetric U germs**, not that no solution
exists. The compact-flux-surface Theorem9 remains valid, including homotheties.

### Precision, not a substantive error

- “Rigidity at the translation ones” means the certified family points and
  their neighborhoods, not all possible exceptional translation data.
- Resonance rigidity is proved at the specified seed and its neighborhood;
  the source explicitly does not certify every point of its six-parameter
  family by the same minor.
- Keep the real pressure hypotheses H and the flux factor a(p) in X18.
- Open density for X15 can be justified globally: the nonzero-K symmetric
  jet manifold is an affine bundle with connected fibers over
  `(R^3 minus {0}) x R^3`, hence connected. A fixed Jacobian minor nonzero
  at one seed is a nonzero global analytic function on it. Its nonvanishing
  set is dense, and remains dense on the open subset U. This short argument
  closes the density wording if all components of U are intended; otherwise
  retain the first referee's component-qualified phrasing.

## 6. Remaining open questions and audit boundary

This audit neither constructs a nonsymmetric germ nor proves global
nonexistence. The stated local rank criteria and certified exceptional-point
rigidity survive scrutiny. The source-lane questions away from the covered
neighborhoods, unrestricted exceptional symmetric profiles, and higher-contact
pressure branches remain open here. At the original rotational seed, retain
the precise category distinctions above; X22 may subsequently strengthen them.

The saved 31 translation-family certificates and eight deformed pressure
certificates were reviewed as exact finite-computation inputs, not all rerun
by X21. The new independent stage assembler covers all mission-specified key
ranks, all regular seeds through stage11, both pressure exceptions, and the
original rotational seed's decisive quotient ranks. No numerical evidence
has been silently promoted to a theorem.

All runs finished. `validate_outputs.py` confirms 27 principal stage/seed
records, including 21 regular cases and 37 nonzero principal minors, plus
the original-rotation quotient/directional checks. Its output is
`runs/final_inventory.json`. Every artifact is below 2 MB.
