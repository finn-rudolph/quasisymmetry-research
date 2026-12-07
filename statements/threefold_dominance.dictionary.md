Last updated 2026-12-06 by the brief writer of M148 (Claude Opus 5.5)

# Dictionary for `threefold_dominance.md`

**Graph fact.** The first sentence of A level-5 invariant threefold dominates the positions; p >= 1 at its generic
position prime (X78) [5d4db2d5] ("Let S be a threefold as in [bd5c8b3e] at fixed complex profiles. Then S dominates
the positions (t, c, d)"), i.e. X78 REVIEW verdict 1 (`swarm/X78/proj6_surfaces.md`), ACCEPTED in the addendum
2026-12-05. The rest of [5d4db2d5] (p >= 1 at the generic prime over t = 0) is not part of the statement. Round 17's
follow-up S2-3 (`rounds/R17/N_proof_map/proof_map.tex`, "Follow-ups", item 3; X88 REVIEW open question 2) asks for a
projected-boundary proof. The statement is therefore already proved; the lane is asked for a new proof.

**Form chosen, against what the proofs use.**
- Use in (N): with N = 0 at the generic position ([866bc8b6]; X89's claim) no dominant threefold exists; dominance
  then excludes every threefold, the threefold half of (T) ([a282cf5c]; at h_F = 0 also [30ee138c]). For that, exactly
  "every threefold as in the statement dominates" is needed, at every complex profile with delta != 0. X78 v1 is
  stated at every profile, so the statement keeps h_F arbitrary (no h_F != 0).
- Hypotheses as in X78 v1 and [bd5c8b3e]: irreducible, D-invariant, the eight rows in I(S), t not constant, t c d != 0
  (the chart). "D != 0 on C(S)" (in [a282cf5c]'s guarded form) is omitted: it is automatic for dim S = 3, since the
  stationary points have a = c + d - delta t/2, u = -sigma, v = sigma, eta = (u^2 - v^2)/2 and lie over the surface
  h_F = (c + d - delta t/2)^2 + 2 delta t c, so the stationary set has dimension <= 2.
- dim S = 3 exactly: dim S <= 3 is [bd5c8b3e] (X88, (I) and (III)); dim S <= 2 dim B (X88 (I)) is given in the brief
  as (K4), so the content is: no threefold over a position surface.
- Chart, field, jets and rows: identical to `invariant_curves_surfaces.md` (see its dictionary for the conventions:
  X88 `proof.md` Sec. 1, section K = 1, rows = X88's eight outputs normalized at K = 1). Files:
  `swarm/M146/attach/rows/` (copied into the lane directory as `rows/`), sha256 as in `swarm/M146/BRIEF_NOTES.md`,
  rechecked 2026-12-06 by M148's brief writer (unchanged).

**Checks** (run through `swarm/sw run M148`; transcripts in `swarm/M148/brief/`).
- `rerun_check_own.txt`: M146's `check_own.py` rerun: the attached field, A and the eight chart rows equal the X88
  referee's independent engine `swarm/X88/review/own.py`, coefficient by coefficient over Q with all 14 constants
  symbolic; jet and chart forms agree (laurent.py). Identical to M146's transcript.
- `rerun_knownjet.txt`: M146's `knownjet.py` rerun: at random rational stationary points (the Killing germs) the
  seven level-5 rows are consistent in the five level-5 constants (rank 3 = augmented rank 3).
- The new parts (pi, the position image, dominance) are definitions only. No known solution is a threefold.
- The trust base remains [c0286807] (level-5 source rows checked only at seven sample axes; S2-2, M145).
