Last updated 2026-11-19 02:23 by the orchestrator (Claude Opus 5.5)

# M46: generic validity of (AX)(i): the condition at infinity (b10), time-boxed (round 8)

You are lane M46 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. Read also `PROBLEM_STATEMENT.md`,
`rounds/R8/STATUS.md`, `KNOWLEDGE.md` (K23, K40, K41, K42, K45, K47), `PRIOR_ART.md` in this directory (revised the
brief; its corrections are folded in below), and above all lanes M42 and M43: `swarm/M42/result.md`, `theorem.md`,
`REVIEW.md`; `swarm/M43/result.md`, `theorem.md`, `NOTES.md`, `REVIEW.md` (its "Open ends" define this lane).

Data: the full symbolic stage-10 core from the cluster is `rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz`
(keys names, p0, guards, elim, L, stage9, stage10), with `core10.log` and the B-top summary
`coresym_L10_summary.json` beside it; the stage-9 core is also M42 `runs/coresym_L9.json.gz`. Do not regenerate the
stage-10 core locally (it dies under the 3 GB limit of `swarm/sw`).

## Question

"(AX)(i) holds for all (h0, g0, s0) off a proper algebraic subset, exactly over Q". M42 Lemma 1 + M43 Lemma 2
(ACCEPTED as conditionals) reduce it to:
- (a) no stage-10 solution at p0 = (1, -2, 3/2) in the M31 model: EXACT (M43 Prop 1, two checkers, referee rerun);
- (c) the stage-10 unknowns a7v, ni7, nr7, s5v (and all 14 stage-9 ones) eliminate triangularly with pivots that are
  constants times monomials in h0, g0, s0, so non-zero on all of U (CORE10 `core10.log`; one engine); s6v is a free
  direction and occurs in none of the 19 derived polynomials (the "pass 10 vars" line);
- the condition at infinity. The exact target is (b10): the closure of V(F, G_sym) (the 19 polynomials in s1v, s2v,
  nr2, nr3, ni2 over U) in U x P(1, B) has no point at infinity over p0; given (a) and (c) this is equivalent to "p0 is
  not in cl(E)". (b9) (the same for the stage-9 core) is sufficient. Restate M43's Lemma 3 for the 19 rows (J0 is 19 x 4).

What is known (M43, its referee, the prior-art check; exact at p0 unless said otherwise):
- the first-residual test fails at five pieces: z_axis = [0:0:1:0:0], O*, z6, the curve C1, an orbit z5 on the sextic
  C2; C5 is cleared except O*, z_axis and C1 n C5;
- stage 10 does not shrink this: all 19 B-tops have Jacobian rank 2 at z5, O*, z_axis, z6 and C1 n C5, as at stage 9;
  rank 3 only on C1. So a stage-10 residual can at most remove C1;
- exact for all p: the isolated orbit C3(p) is z5 with h0 replaced by s0; it meets z5 exactly on h0 = s0 (at
  (1, -2, 1) only five components remain). This collision is the likely h0 = s0 escape (numerically sigma ~ eps^2, K47);
- C3 and C4 have rank 4 at p0 (a rank-4 variant of Lemma 3 applies; not yet written); C4 also vanishes at (1, -2, 2),
  which is on none of M31's four degree-drop planes;
- a parametric `minAssGTZ` of the B-faces over Q(h0, g0, s0), or on a line through p0, gave nothing in 540 s; at a
  rational point it takes 16-35 s.

## What to do (time box about 6 h, two gates)

1. Gate A (about 2 h): persistence of C2, C4, C6 near p0, by interpolate-and-verify (fit the components at rational
   points, verify by substitution into the symbolic B-tops; done for C3 in the prior-art check); the proof of the
   rank-4 variant of Lemma 3 and its test at C3, C4; the stage-10 residual along C1. Write the exact list of points at
   infinity over p0 that remain uncleared.
2. Gate B, the positive control at z5: with C3(p) explicit, the local equations at z5 on the line (1, -2, s0) must give a
   branch with sigma ~ (s0 - h0)^2 exactly at s0 = h0, uniformly in p (coefficients that vanish at p0 tracked to first
   order in p - p0). If two weighted levels do not reproduce this known escape, stop: the method cannot certify O*.
3. Only if Gate B passes: O* (a triple point with four boundary branches; M42's rounds 1-4 did not clear it), then
   z_axis, z6, C1 n C5, at most two weighted levels each; stop if a new regime opens at level 2.
4. If (b10) is proved: state the generic theorem for (i) with the hypotheses as restated above, and the exceptional set
   as far as it is known. If not: the exact list of what remains, for `KNOWLEDGE.md`.
Do not repeat what K41 rules out (weight scans, mixed-volume reformulations in these coordinates).

## Deliverable and stop

`swarm/M46/theorem.md` (proofs; exact checks by two independent scripts; K40: one leg off `qslib`), `result.md` with
evidence levels. Stop when (b10) is proved or refuted, at a failed gate, after step 3's stop rule, after about 6 h, or
when your context is nearly used up. The likely end (prior-art check): z5 understood, O* open; say so plainly if so.

## Practical

Model: Fable, effort max. Cores 8-11; 3 GB per run; one heavy run at a time. msolve only through `qslib.msolve` or
`swarm/sw run`; Singular installed. Cluster requests: `rules/LANE.md` (`swarm/sw ask`).
