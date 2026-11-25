Last updated 2026-11-25 09:31 by M86 (Claude Fable 5.2)

# M86 cluster requests

**No request of M86's own so far.** Everything M86 added runs on the workstation in minutes and under 2 GB
(`swarm/M86/work/`, logs `swarm/M86/runs/`).

## Which of M85's requests item 3 still needs (for the orchestrator)

Item 3 (the class t = 3 mod v on g0 = 6 at 65521) is decided by these three answers, which are still pending:

| request | job | what it gives |
|---|---|---|
| M85/FRECON nr2wt | 30367048 | (T2f) of nr2wt (k = 4) |
| M85/FRECON2 nr3wt | 30370912 | (T2f) of nr3wt (k = 5) |
| M85/FRECON2 Z2 | 30370917 | (T2f) of Z2 (theta = T; its D(3) != 0) |

Reading: `swarm/M85/result.md` Sec. 6 (the line "FRECON <unit> k=<k>: (T2) in family form HOLDS at 65521 and 65519";
"RECONSTRUCTION FAILED" or a Singular time-out is unfinished: rerun with 150 primes in the same scratch).

**No longer needed for item 3** (`swarm/M86/theorem.md` Sec. 3: cut and cvt are closed at t = 3 mod v by Proposition K,
whose mod-p hypotheses were checked here at 65521 and 65519):
- M85/CERTP utP, vtP (30458358, 30458359, 30458360, 30416216; 380 GB each). Their answer "D(3) != 0" would be a second
  method for hypothesis (K1) (T U in Ibar at the bad corner points), no more. If the fair share matters they can be
  cancelled; if one finishes, send it: it is a cross-check.
- M85/RADP (30376050, 30376053, 30376056, 30376059, 30376063; 256 GB each): hypothesis (R1) of M85's Lemma R is not
  used any more. An answer "1" would be consistent (a reduced boundary has no embedded point); an answer "0" would
  not contradict anything. They can be cancelled.
