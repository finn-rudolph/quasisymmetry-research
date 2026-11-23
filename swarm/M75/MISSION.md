Last updated 2026-11-23 01:47 by the referee of X41 as prior-art checker of M75 (Claude Opus 5.5)

# M75: where stage-11 failures can reach s0 = 0 through the symmetric family, after X41 (I43, re-aimed)

You are lane M75 (Claude, Fable). Rules: `rules/COMMON.md`, `rules/LANE.md`.

Model: Fable (the user's choice; fresh context, not X41 resumed). Cores 12-15 (`swarm/.state/M75.cores`), 3 GB per
process; `SW_MEM_GB` up to 6 for one run at a time. Kind: **exploration lane**: no required result; `result.md`
records what you tried, observed and suggest, with evidence words, and a section "What this says about the
structure". **Time budget: 150 minutes**, ending at a checkpoint (`rules/LANE.md` item 7): then finish the current
step, start no new long run, write `result.md` with "Next steps" and stop; the orchestrator decides what follows.

Read `PRIOR_ART.md` first: it answers the question as first posed, and this brief asks what is left.

## Working style

- Create `NOTES.md` at once, with a status line; write ideas (with reasons for and against) and results (file,
  evidence word) into it as they come, in plain prose. A successor must be able to continue from `MISSION.md` and
  `NOTES.md` alone. `swarm/sw sync M75 <TAG> "<one line>"` after each notable result.
- The sub-questions are a map. Follow a better lead if you see one and say why in `NOTES.md`.

## The question

Notation of `swarm/X41/REVIEW.md` Verdict 1: L = the symmetric jets {s0 = s_j = nr_j = ni_j = 0}, background
a = (a2, ..., a8) free; J_L(h0, g0, a) = the linearisation along L of qexp's raw stage-L conditions in the normal
variables; Gamma11 = the (h0, g0) with g0 != 0 over which J11 has a kernel vector with v_s0 = 1 at some finite a.

Known (graded in `swarm/X41/REVIEW.md`; facts a43ac028, 3806c377, 812095de): Gamma11 is finite, empty on h0 = 0 and
on g0/h0 = -16, -8, 2, 8; its constructed part is one Galois orbit of 1612 pairs (68 real, 38 in g0 (g0 - 4h0) > 0),
and at each of them the full stage-11 germ is symmetric with (h0, g0), the background and a8 moving. So I43 as first
posed is answered (`PRIOR_ART.md`, "What is already answered").

The question now: **can stage-11 jets that fail (i) (s0 != 0) approach the symmetric family at s0 -> 0 anywhere
else, in particular inside the closure of D_ell (on the face s0 = 0: g0 (g0 - 4h0) > 0, which contains h0 = 0)?**
Two routes remain open, besides the non-constructed points of Gamma11 (excluded here, see Limits):

1. **The v_s0 = 0 half, exactly.** Prove (or refute) that J11 restricted to s0 = 0 is injective at every finite
   background over every (h0, g0) with g0 != 0, h0 != 0; and on h0 = 0 modulo the top tail (-8 e_s7 + e_ni8), which is
   an exact symmetry of the stage-11 conditions there (M64's identity, REVIEW Verdict 1). With Gamma11's finiteness
   this completes the first-order statement: off Gamma11, no non-symmetric stage-11 jet near any finite point of L.
   Known: exact at (1, 6) (X41 turn 1, a left-inverse certificate); mod p at a few points and the census of
   `swarm/X41/review/census_ii_L11_p43.txt`; on h0 = 0 modulo the tail at seven points; one msolve run over the whole
   chart died at 2.5 GB (`swarm/X41/review/iihalf.py`). Hints: on X41's chart D != 0 the problem is a homogeneous
   12 x 3 (stage <= 9) or 56 x 3 (stage <= 11) system in (v_s1, v_nr2, v_nr3) over Q[h0, g0, a2, ..., a7]
   (`swarm/X41/runs/reduced_L11.json.gz`, s0 column dropped); a generic statement follows from a finite model over a
   local ring at one closed point (K75); the special strata then need their own tests. Is there a reason (the linear
   part of the (ii)-system at s0 = 0, M27 Sec. 4) that makes this a one-line argument?
2. **Escape along L.** Injectivity at every finite a is not uniform in a. Are there sequences of stage-11 solutions
   with s0 -> 0, normal coordinates -> 0 and background a -> infinity, over (h0, g0) tending to a point of the face
   s0 = 0? In the blow-up chart x = s0 xi the face is the normalized resonance system; escape is its behaviour at
   infinity in a weighted completion of (a, xi) (X41's scaled chart fixes weights: h0, g0: 1; a2: 3; a3: 5; v_s1: 2;
   v_nr2: 1; v_nr3: 3; a4..a7 by their parameter-only affine pivots). The regime where the normal coordinates are not
   of order s0 belongs to route 1 at infinity. Calibrate on stage 10: one of the nine resonant backgrounds escapes
   through a3 as (h0, g0) -> g0 = -6h0 (`swarm/X41/guard_escape.md`); your leading systems must see it. Then stage 11:
   over which (h0, g0) can a leading system at infinity have solutions, are any real, are any in g0 (g0 - 4h0) >= 0?

What we learn. If both close: at stage 11, failures of (i) reach the face s0 = 0 through the symmetric family only
over the finitely many non-constructed points of Gamma11 (possibly none; I47), an exact local picture of the edge of
Z_11 at s0 = 0. If escapes exist: explicit families of stage-11 jets that approach L at infinity as s0 -> 0, with
their (h0, g0) and reality: the first explicit place, near the symmetric family, where (i) at stage 11 is closest to
failing. Either way, this addresses only the edge s0 = 0 of D_ell, never its interior, and never decides (i) at a
point of D_ell; write every claim with that scope.

## What is wanted

- Answers to 1 and 2 as far as they go, with evidence words, in `NOTES.md` as you go and in `result.md` at the end.
- For 1: an exact statement with its strata (case table, implication directions, K33), or the strata where it fails.
- For 2: the weight cones examined, the leading system on each, which are decided (and how), which are not.
- "What this says about the structure" and next steps (what, how long, which resources).

## Standards

- Evidence words of `rules/COMMON.md`. A point mod p is a CLAIM about that point; slices never speak for all
  parameters (K20); a statement "for all (h0, g0)" needs them symbolic or an argument, with every pivot a guard
  (K19, K58). A claim that would change a fact needs a second engine (e50: `swarm/X41/review/e50_fibre.py` shows how to
  get J from it independently of qexp) or a hand proof a referee can follow.
- A large root is not an escaping root (K47): follow it across several scales. Keep "near L" and "for all jets" apart.
- Tool pitfalls: `knowledge/INDEX.md` (msolve inputs through `qslib.msolve.write_input`, lint others; `OMP_NUM_THREADS`
  under `ulimit -v`; kill only your own processes, by PID). Random normalisations can miss a kernel in their
  hyperplane (probability about degree / p): repeat with a second one before relying on it.

## Limits

- Exploration, local only: no cluster requests in this lane (if a run needs the cluster, describe it under Next
  steps). One heavy process at a time; 3 GB, 6 GB for a single run when needed (say so in `NOTES.md`). Write only
  inside `swarm/M75/`; logs as `.txt`, nothing over 2 MB, regenerable outputs not committed (commit generator + hash).
- Not in this lane: locating the non-constructed points of Gamma11 (X41's T-branch rank-3 circuit, the A18 and off-T
  containers; I47: a separate pipeline lane), re-deriving X41's graded results, stage 12, plane campaigns on CORE10.
- Stop at the time budget, when 1 and 2 are answered, or when your context is nearly used.

## Required reading

`PRIOR_ART.md`; `swarm/X41/REVIEW.md` (all); `swarm/X41/result.md` Sec. 1-3, 6; `swarm/X41/scaled_chart.md`;
`swarm/X41/parameter_structure.md` Sec. 2; `swarm/X41/structural_analysis.md` Sec. 1, 7; `swarm/X41/guard_escape.md`;
`swarm/X41/guard_reductions.md` (the tail); scripts `swarm/X41/prior/jL.py`, `sigma.py`, `second.py`,
`swarm/X41/reduce.py`, `swarm/X41/affine_reduce.py`, `swarm/X41/review/*.py`. `swarm/M42/PRIOR_ART.md` check 3 and
correction 6; `swarm/M46/theorem.md` Lemma E. Facts: a43ac028, 3806c377, 812095de, 90646929, fc3ae9bc, 6394de0d,
f785685f, 322e3b60. Knowledge: K20, K26, K33, K47, K53, K70, K75 in full; `knowledge/attempts.md`, (AX)(i), the X41
line. `rounds/R10/IDEAS.md`: I43, I45, I47.
