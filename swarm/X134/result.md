# X134 — kernel replay of 250 frozen certificate acceptances

**243 of 250 frozen propositions have verified kernel proofs as of 04:50 EST on 11 December 2026.** The complete project check has no confirmed terminal result. The orchestrator restarted `lean/check.sh` as cluster job 32616742 at b4dd6b8 after freeing 32 GB of scratch space. Earlier jobs 32612371 and 32615043 hit the storage quota. The corrected C1 and Alt3 sources are present in the restart, and its Lean tree is identical to this reporting revision. All local runs have finished.

[The per-statement ledger](kernel_status.tsv) records all 250 names, their evidence, the workstation artifact snapshot and the available axiom reports. The workstation had 178 current production artifacts. Another 41 production proofs were accepted by the successful row jobs on byte-identical source closures. X118’s cluster report covers 22 further unchanged proof closures. The alternate workstation replay also proved the exact named Alt3 W11 and R0Xi statements. Both have only the three standard axioms. [Local reproducer](cluster/small_alt3.py)

The seven outstanding proofs are the M155 Alt3 finite series rows R1W12, R2W21, R3H04, R4H13, R5H22, R6H31 and R7H40. Their published coefficients already passed the final comparisons. Verification of the intermediate arithmetic is the remaining step. [Guard probe](cluster/alt3_guards.py)

## What the measurements show

The large time and memory costs of the original series proofs are avoidable. In the original De proof, loading the frozen input, checking the speed and validating the expected coefficients each used about 0.8 GB. Comparing the stored coefficients with themselves took 12 seconds and 0.9 GB. Computing the residual coefficients took 551 seconds and 60.9 GB. On R3H04, both attempts to force the original residual exhausted a 256 GiB allocation. The more expensive attempt stopped after 58 minutes 54 seconds at 267,816,404 KiB RSS. [Phase measurements](measurements.tsv)

The replacement evaluates the shared chart inputs and powers once, verifies the intermediate windows in bounded groups, and derives the original checker equation from the verified intervals. The two M152 chart descriptions are definitionally equal, so the 15 Full proofs reuse their Alt2 counterparts. One cluster build accepted Dv and all eight polynomial rows on both charts in 28 minutes 45 seconds, including R3H04. Its maximum process RSS was 16,170,568 KiB and its batch peak was 127 GB. The De proof already passed under a documented finite budget. Its Full sibling took 5.5 seconds. [Kernel evidence](kernel_evidence.txt)

| Other kernel checks | Result |
|---|---|
| Four M155 finite charts | 25 public proofs in 28:03, at most 6,085,488 KiB per process |
| Two M155 square-root charts, W0p1 and W0m1 | Nine public proofs each in 15:33 and 14:46 |
| M164 RA and RB | All 46,740 original grid points in 14:32 with two local workers. On the same 16 points the direct calculation took 16.70 seconds and the checked specialization took 1.27 seconds |
| Five C1 derivative acceptances | All five public proofs built locally. Row 2 went from an interrupted 4 GiB check to 3:12 at 1.70 GiB |
| R43 and Alt3 branch trees | Both passed with scoped finite budgets in 209 and 368 seconds. The 166- and 671-node certificates needed no extra state data |

## Scope and reuse

The 865 frozen files match their registered hashes. All 1,428 new draft data hashes match. The final static project scan covered all 4,922 Lean files and all 2,431 register rows. It found zero forbidden constructs, register errors or missing entries. The kernel verifies each packed-table proposal against the calculation specified by the frozen checker. The four corrected Alt3 tables that failed to elaborate on the earlier revision built in 81.33 seconds total at 1,222,360 KiB. Sixteen of their accumulator windows contain 2,679 distinct packed literals, all odd, with at most two distinct literals sharing any low 64 bits. [Audit script](cluster/audit.py)

The source departs from X118’s monolithic decision in the measured large cases. It shares chart windows, checks disjoint resultant intervals, specializes a bivariate polynomial once for each grid column, and verifies the exact balanced sums from the frozen derivative checker. There is no mathematical GAP, no proposed change to a frozen statement or hypothesis, and no named missing lemma in the submitted proofs. The checked prefix powers and the Horner specialization lemma can be reused for other certificates with the same interpreter or grid. The semantic derivative theorem and the wider MHD implications remain separate graph obligations.

Across the transitive import closure of the 250 public proof modules, none of the 3,885 QS modules has a source occurrence of `sorry`, `admit` or `sorryAx` after removing comments and strings. Direct axiom queries on the 178 local production proofs and both locally replayed Alt3 proofs found only subsets of Lean’s three standard axioms.
