# Orchestrator fact check of M29's guide

## Draft 1 (16 Nov, bafe510)

Checked against `swarm/ORCH/referee_round3.md`, `swarm/M27/result.md`, `swarm/M27/theorem.md`, `swarm/M26/stellarator_vacuum.tex`
and `swarm/ORCH/cluster/JOBS.md`: Section 1 (headline theorems, status lines), Table 2 (results), the count table of
Section 4, Table 5 (evidence), Section 6.6 (what the computations hide), Section 7 (open questions).

- Headline theorems, hypotheses and status lines: agree with M26 Theorems A/B and M27 Theorem A. Degree 46 and 32799 terms
  of C8: agree with `swarm/M27/theorem.md` l. 247. Count table arithmetic: correct.
- Table 5, row (AX), last column: "(i), (ii-a) with free parameters: out of memory at 64 GB; resubmitted with 380 GB" is
  not accurate. What happened: the parametric run of (ii-a) (AXP2 at 65521, 96 GB) has been running since 16 Nov 15:08
  and has not finished; the parametric runs of (i) (AXP1, M25's AX) never started before the maintenance window. The
  runs that ran out of memory at 64 GB were the GUARD LOCI of (ii-a) (h0 = 0: AXP2h; 8 h0 + g0 = 0: AXP2b). All
  pending (AX) runs were resubmitted with 380 GB, 24 h and a pair cap; they start after the maintenance window (17 Nov).
- No other discrepancy found.

## Draft 2 (16 Nov, eaad7a0; Opus continuation of M29)

- Theorem 1 status changed to "proved in outline" via (AX): justified. M27's Theorem A rests on M25's level-1/level-3
  line equations, which the referee accepted in outline only (referee notes, M25 section); via (P_G), (U), (S) it stays
  "proved" (M26 Theorem A).
- New argument of the guide (Section 1, after Theorem 2): X15's regularity cannot hold for 6 <= L <= 8, by Krull's
  principal ideal theorem against the count table (params - conditions = 40 > 3L + 14 = 38 at L = 8). Checked: the
  regularity condition is a non-vanishing minor, so at a regular point the complex variety is smooth of dimension
  3L + 14, while every component through the point has dimension >= 40; the argument is sound for L = 8 and is marked
  "argument of this guide, not refereed" in the text, as it should be.
- Table 5, row (AX): corrected as requested.
