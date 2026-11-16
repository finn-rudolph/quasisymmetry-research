# X32 working memory

Status: active; building invariant pressure prolongation on the complete X27 second-jet normal form. No stage-12 decision yet.

Read protocol/SEARCH/MISSION in order; read referee M19/X24/X27/X29, X27 pressure derivations and beta0 certificate, M19 Cartesian engine/invariant solver, X24 circuit/chart architecture, X29 compact/projected pipeline. Internal helpers audit pressure foundations and compaction, confined to X32.

Plan and reasons:
- Use division-free one-system rows F E1, div B, B.grad p, F Q with F0=1. Unit multiplication preserves finite-stage solutions and the constant highest symbol. This avoids repeated reciprocal polynomial swell.
- Exact invariant symbol elimination, preserve ALL higher jet/profile coordinates; eliminate only constant or explicitly localized unit pivots. Record pivots and compact variables only after they disappear from all jet coefficients/equations.
- Validate original M19 rows, X27 exact beta=0 Z6, invariant symbol/counts and an exact t=0 positive control.
- Push generic and beta=0 rational slices to stage12; package large jobs in cluster/ and ASK orchestrator. Then modular decisions / Q certificate if feasible.

Important hypotheses: c=C(0)!=0, B0=e_z, dp0=e_x; second-jet parameters (alpha,delta,d,c1,r,q). beta=delta+1, t=[c(2alpha-c-d)+q-r+delta+(c1-d)/c]/2. Rank two requires delta!=0 plus nonzero grad G, not just delta. beta=0 kills pressure-stream first transfer and must not be removed by generic pivots. Normalized strain, not raw sym Du, is the defect.

Evidence so far: only inherited accepted results; no new exclusion. Finite jets never imply a field or compact tori.

Round 1 result: exact polynomial quotient model and complete invariant symbol implemented (`mhs_model.py`, `symbol.py`), with a proof of equivalence in `theorem.md`. Generic second jet (c,alpha,delta,d,c1,r,q)=(1,2,1,1,2,1,3), beta=2,t=3, yields an exact-Q polynomial Z6 chart with 24 free coefficients. Adding six second-jet parameters and C0 reconciles M19 dimension31. Saved `runs/generic_p0_L6.*`.
Validation PASSED: independent original M19 comparison at stages3,6,12, both primes32003/32009; every top-symbol column at those stages; six random specializations of the Q chart (`runs/pipeline_validate.json/.txt`). Exact-Q X27 beta0 Z6 and two polynomial rank-two t0 controls pass ALL1794 original stage12 rows (`runs/validate_controls.txt`; proofs `pressure_foundations.md`). No exclusion yet.
Active run: first generic complete stage12 attempt, SW_TIMEOUT600, SW_MEM_GB4, log `runs/generic_32003.txt`; full higher coefficients free, stop if accumulated terms exceed1,000,000 after a stage. Initial printing issue (flint integer JSON conversion) fixed before this run; mathematical validation unaffected.

Round 2 computational boundaries: raw generic reaches L10 (23 equations/23 active,121406 equation terms,2528047 jet terms); raw beta0 reaches L11 (79 equations/42 active,310061 equation terms,1962456 jet terms). Both stopped normally at explicit term caps; no ideal decision. Full intermediates and all tails retained in chunked artifacts. Root now benchmarks `reduced_model.py`, polynomial remainders modulo existing equations (ideal-preserving, no new inverses). Cluster standalone generator and interpretation README prepared for generic,beta0,beta0_sub and r-line. A helper is writing exact W-saturated solver export. Zero-strain complete second-jet analytic continuation proof is being independently refereed.

Notable proved result: Theorem Z (`zero_strain_theorem.md`) says EVERY real invariant second jet with c!=0,t=0 has an analytic Euclidean-symmetric MHS continuation; if delta!=0 it can be chosen rank-two. Handles all low profile data and beta=0. Complete CK/Killing-GS proof, independently checked by zero_strain_referee (audit file forthcoming). This proves full zero-strain second-jet survival, not propagation of zero strain from a point and not arbitrary higher-jet continuation.

Round 3: added complete W!=0 Laurent chart (`rank_model.py`); W is a free coordinate with explicit inverse, never fixed. On beta0_sub=(1,1/2,-1,0,0,0,0), it reaches exact-Q L10 (50 equations/29active;1.41M jet terms), then termcap; no exclusion. Its L5 polynomial already shows the real pivot boundary W=2/3 is impossible (positive quadratic); an independent original-Phi certificate is ready but not run yet.
`solve_export.py` smoke PASSED on Q6 -> F32003 with rank+strain localization: completed nonunit leading basis (expected). It canonicalizes every modular coefficient and preserves free projection parameters, uses bounded chunk outputs. Cluster README now includes actual solver commands. `groebner_model.py` provides optional early full-basis reductions, not yet tested.
Current single heavy run: `resume_model.py runs/beta0_p32003_L11.json --tag beta0_complete`, SW_TIMEOUT600/MEM4GB; restored all1,569 coefficients and1,962,456 terms. Advancing the full last symbol cokernel to L12; log `runs/beta0_complete_32003.txt`. Next: close this run, independent boundary certificate, earlyGB or simple slice; cluster remains requested.

Additional exact-Q identity / real exclusion: original M19 equations independently give Phi_z-Phi_y=P/2 on beta0_sub, where P=W²-12WA+40WK+64K²-3W+8A-32K+3, A=p_xyy/2, K=(B_y)_yy/2. At W=2/3, P=64(K-1/24)²+4/3>0: no REAL stage5 completion on that boundary. `beta0_sub_boundary.md`, exact script `beta0_sub_certificate.py`, PASS2.54s `runs/beta0_sub_certificate.txt`. No whole-second-jet or complex exclusion. This justifies a W(W-2/3)!=0 chart for ALL real rank-two solutions on this slice; helper implementing it.
First beta0 L12 resume hit MemoryError in optional span_reduce's eager Python dictionaries, not the field assembly. Fixed with conservative pre-cap and clearing unused high reconstruction X before final elimination (free variables/equations unchanged). Retrying same exact stage12 from full saved L11, log same path; current session active.
