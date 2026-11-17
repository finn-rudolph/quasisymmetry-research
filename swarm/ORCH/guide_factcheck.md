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
