STATUS 07:11 | now: URGENT: REQ X329/jets 80b662a in worktree JOBS | since last: Q2 kernel test passed with chart correction | next: solve the lower pivots and connect M330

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
