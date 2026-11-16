# X35 working memory

Status: active; protocol and mission references read. No new Q exclusion yet.

## Task and evidence boundary

Certify X30's six-variable `runs/generic_h.ms` unit ideal over Q, then
combine the exact chart cover into the all-eta mode-2 formal obstruction.
The cluster's unit ideals at 32003/65521 are CLAIMs, not Q proofs.
Only write X35; Python through `swarm/sw run X35`; six cores 6-11,
at most 4 GB and one heavy process. No network or package installs.

## Initial review

- Read README, SEARCH_INSTRUCTIONS, MISSION, requested referee sections,
  X30 result/theorem/certificate/cert_method, generic review/handoff, Z0
  and E0 proofs. Exact exclusions of D1,D2,D3,Z,E and eta=+-1 already exist.
- Original guard is g=x*y*D1*D2*D3*Z, not gE. Pressure reduction adds
  E=y-1-3w; its complement is independently excluded. Physical x,y>0.
- Existing 15-by-6 pressure module yields large necessary trivariate
  minors (8179+ terms); a naive repeated resultant may grow severely.
- Existing eta=1 proof succeeded with degree-preserving modular
  resultants plus exact rational kernels. Merely repeating modular
  Groebner solves cannot fill the characteristic-zero gap.

## Parallel read-only/math tasks

- `structure`: seek a smaller necessary exact system; owns
  structure_review.md and structure-prefixed scripts.
- `certificate_design`: prepare standalone exact-Q Singular Bezout
  generator and independent verifier, cert_-prefixed files.
- `scope`: audit all chart/hypothesis conditions; owns scope_audit.md.
Only parent syncs, and heavy computations are coordinated.

## Next round

Inspect original low-degree pressure/geometry structure, select a bounded
local probe that can produce a useful certificate, and prepare a fully
reviewable cluster package if the exact-Q core exceeds local resources.
Do not state the all-eta claim as proved without an exact certificate.
