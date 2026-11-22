Last updated 2026-11-22 00:51 by M65 (Claude Fable 5.2)
First attempts, kept for the record (see NOTES.md):
- search_T859_from161.txt: Newton for three rows at once from fibre points: no convergence.
- et_k22_up/dn, et_k34_up (.txt, .json), et_*_first.txt: natural-parameter continuation of H_R in g; the "folds" are
  artefacts of a relative jump filter (a coordinate crossing zero).
- etarc_*_relscale.txt: pseudo-arclength with per-coordinate relative scales (stalls); etarc_*_paused.txt: runs cut by
  a wall-clock limit after the session was paused.
- etarc_k22_m_first.txt/.json: the run that found the sign change of sigma; its Krawczyk FAILED because the Jacobian of
  'ET' missed dq/dg, dq/ds; etarc_k22_m_newton_linear_before_fix.txt shows the linear Newton convergence (rate 0.014).
  The zero itself was right; certificate after the fix: ../etcert_ET1_k22.txt.
- etcurve_ET1_first.txt: walk along E_T(R) with too large steps for the CORE10 leg.
