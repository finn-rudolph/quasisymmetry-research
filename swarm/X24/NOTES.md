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

No numerical claims made. Next: inspect Cartesian implementation, build reproducible three-level transfer and
low-jet guards, and run short exact experiments before attempting symbolic elimination.
