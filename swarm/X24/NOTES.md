# X24 working memory

Status: ACTIVE, 2026-11-15. Mission/protocol read in requested order. No result yet and no computation running.

Scope: MHS class (b), rank-two stratum U, far from symmetry. All writes stay in X24; root alone syncs. No network,
packages, or direct git. Python only via `swarm/sw run X24`; at most one heavy job, max 4 GB.

## Starting facts and evidence
- M19 theorem Lemma 1 proves the exact extension test `[Phi]_(L-4)=0`; stage 11 has 36 such coefficients, with 19
  new conditions after the observed affine absorption. M19's full transfer ranks remain sampled mod-p claims.
- M21 Lemma A has a written proof but is not yet independently refereed. Its second-generation A-part formula
  remains sampled mod-p evidence; do not import its general finite-type statement as established without checking.
- M20's intrinsic-frame notes are a reduction, not an existence/nonexistence decision.

## Current round
1. Independent derivation and exact check of the vacuum identity and MHS strain identity (internal helper `strain`,
   owns strain_derivation.md / strain_check.py).
2. First/second-generation transfer, gauges, exact finite-type hypotheses (helper `transfer`, owns
   transfer_derivation.md / transfer_symbolic.py).
3. Explicit core design and degree/count audit (helper `core`, owns core_design.md / core_export.py).
4. Root: exact arithmetic transfer experiments, evidence audit, theorem consolidation.

## Round 1 findings
- Exact finite-field experiment (`transfer_experiment.py`, `runs/transfer_p32003_s24.txt`): at a random Z3 point
  with C0=2, G0=8146, W0=31975 and nonzero normalized strain mod 32003, the level-n symbol dimensions are n+7,
  seven survive one generation, and ONE survives two generations for n=6,7,8 (three for n=5). This is a sampled
  CLAIM, not a general rank proof. Independent dual-number Jacobian check passed. Run completed in <1 second.
- Consequently the vacuum two-generation injectivity must not be assumed for MHS. Next test: third generation
  with an exact Z4 background; inspect the persistent direction's profile/pressure components.
- Full first transfer derivation underway: normalized H=S_u-((C'-D)/C)sym(u tensor dp) controls non-symmetry,
  not raw S_u. X18 already proved the scaled-Killing correction; new proof extends its formula to arbitrary Z2.
- Exact finite-stage fallback: stage11 is affine in levels7..11 over the 6-jet. A polynomial-circuit export will
  provide all equations without relying on an unproved infinite finite-type assertion.

Active CPU: internal helper transfer's short symbolic first-transfer audit. Root experiments queued until it ends.
