STATUS 07:15 | now: WAIT M330, committed clean, please pass ConicFifth at 4ee80d1 to X330 | since last: shared layout and uniqueness ready | next: solve F and compare H, L

X329, branch X329. BRIEF.md and pressure guide apply. Clock 07:07 to 12:07.
23F takes 19π as a parameter. Use Conic.orbit, Orbit.independent on 19π
and the given triple. Derive F,D,Hreg,L83 and use regular_tests_excluded.
Sources X324 NL1a and chain_check.txt, X328 interface. No mathematical gap.

80b662a corrects QS.Lib.ConicChart.tau. At full speed only, s.den - s.num
is zero. A literal zero term in the sparse input survived arithmetic and
made the finalCheck fail on Q2. Filtering zeros confirmed the row, and
omitting the zero term in tau made the original check pass. Other speeds
compute the same three terms as before. This shared file causes a rebuild
when integrated. Keep X328 and X330 on their existing revisions for their
own jobs. First-column test with the fix 3.83 s wall, 1473728 KiB peak.
The request uses the X328 driver at ba5dd32 with the names changed.

M330 needed now (CertStep, FullSpeedTest*). Please tell X330 I am
providing QS.Lib.ConicFifth with the reindexing into Conic.base and D3
uniqueness. Proposed API QS.Conic.fifthPoly p for any p using fewer than
22 slots (incl. raw tests), QS.Conic.eval_fifthPoly h (p := p) hb giving
eval (base ...) (fifthPoly p) = eval (Pressure.FifthValues.point ...) p
for hb : Products.below 22 p = true. Applications need eval_below for
M330's raw tests at pt1. Both B13 and B31 pivots appear dispensable in 23F.

Like X328/jets, the staged jets driver needs the 649ca1a correction
(check.log in scratch). Corrected in this branch after 80b662a.

4ee80d1 contains lean-pressure/QS/Lib/ConicFifth.lean as proposed. Scratch
version with the two relevant M330 definitions copied at 668cc93 passed.
Build after merge. Please tell X330 to take just this file for the common
interface, also useful in 29′ for Orbit.expansion_unique and Orbit.fifth_unique.
X329/jets submitted as 33926464.
