You referee an audit for the quasisymmetry swarm (`~/Code/mhd`, branch `swarm`): `rounds/R16/theorem_1_audit/AUDIT.md`
(its prompt: `PROMPT.md` there). Read `rules/COMMON.md` and `rules/REFEREE.md`. Apply REFEREE.md to the audit in
place of a lane: what it calls the lane's result is the audit's claim; its review file is
`rounds/R16/theorem_1_audit/REVIEW.md`, your scripts and logs go into `rounds/R16/theorem_1_audit/review/`. Change
nothing else, and do not commit. Cores 12-15, memory 2 GB: `SW_MEM_GB=2 swarm/sw run T1R <script>`. Graph facts:
`swarm/sw facts show <id>`; read only those you need. Time limit 2 h.

**The claim.** On the reviews' grades as of 5 Dec, (T) at h_F != 0 implies (N), hence (N_sigma) and the conclusion of
Theorem 1 (M24's Theorem 1 [c288533e], `swarm/M24/theorem.md` Sec. 5) without (AX). The audit calls the composition
M1 and grades it CLAIM until refereed.

**Check, reading every cited verdict and source yourself (not the audit's summaries of them):**
1. The nine steps of "The composed argument": each step's correctness, its inputs and their grades.
2. Link 1: that Theorem 1's hypotheses (regularity included) give a pair as in (N_sigma) and (N).
3. Link 4's caveat on the rescaling delta = 1 and the sign of h_F: is "h_F != 0" what the chain needs and what the
   reviews prove?
4. Link 5: that the strata off (T)'s chart (K Kb = 0, one-sided Q = 0) cannot occur for a real field as in Theorem 1.
5. Link 6: that the case split covers all of (T) at h_F != 0, every complex profile, on its chart; trace each node
   to its verdict and grade.
6. "Errors and mismatches", item 1: the wording of (T) [a6f912ca] (the Da Db guard, D not identically 0). Does a
   stationary family threaten the chain, or only the wording?

Grade M1 (ACCEPTED, accepted in outline, CLAIM, rejected) and say exactly what is missing for the next grade.
