Last updated 2026-11-22 10:53 by the M69 prior-art check (Claude Opus 5.5)

# M69: no lane recommended (U13 with I25(a) answered by the prior-art test)

The question agreed on 22 Nov, "is X38's conic intrinsic?", was answered by the first test of the prior-art check
(`swarm/M69/PRIOR_ART.md`, scripts and logs in `swarm/M69/prior/`; CLAIM, mod p, samples, one exporter chain). An
exploration lane built around it would explain a property of a certificate's column choice, not of Z or of (i).
Hence no brief for a lane; below, what the orchestrator may record, and the plan of the one computation the user might
still want (a second plane), with the reasons not to run it.

## What was found (pointers in PRIOR_ART.md)

- X38's sections degasc and degasc_r7 share exactly the homogeneous quadric cone Fq: 48 g s = (g - 8h)(g + 14h) in
  (h, g, s)-space (not the cubic 16 h g s = ...), at both primes; on h0 = c it is the conic 48 g s = (g - 8c)(g + 14c).
  The support and the three sections are canonical (relearned on h0 = 1 they equal X38's).
- Cause: a syzygy of the stage-11 core rows with cofactors of total degree <= 5 that, on Fq, avoids all columns that
  degasc or degasc_r7 leave out; no degree filtration of the support drops rank there, the full support has generic
  rank and is consistent there, degasc_rev does not vanish there. Not intrinsic to (i) (X38 closed F at stage 11; its
  referee found stage 10 at eight conic points), not in the stage-9 branch or degenerate-fibre locus (32 fibres mod
  65521, 16 of them on F or Fq, all reduced of degree 536), not in a recorded locus.
- The question's premise was mis-posed: the route's cost is the certificates' degree, not the residual. The same
  sections have degree about 1600 in h alone, so a certificate over F_p(h0) by X38's interpolation needs about 1600
  planes' worth of samples (I25(c) walled by size); a single further plane costs X38's 100 core-h again.

## For the orchestrator to record (if accepted)

- `rounds/R10/IDEAS.md`: U13 -> explained (artefact of the two sections, extended as the quadric cone Fq; mechanism;
  M69 PRIOR_ART.md). I25: (a) done by M69's prior test; (c) walled by the h-degree about 1600 (measured on an h-only
  line, 1595 / 1602 / 1603 at 2147483647); (b), (d) unchanged.
- A ledger candidate: the shared locus Fq and the stripped factors g - 2h, g + 4h are homogeneous in (h, g, s) and the
  line denominators have equal degrees on h0 = 1, 3, 5, although the core has no scaling symmetry (M46 `theorem.md`
  Sec. 3, M64 `result.md` Sec. 5). Unexplained; possibly the jointly homogeneous top parts of the rows (M46's B-tops);
  M68 checks the cone structure of the stage-9 loci at the same time.
- Knowledge: K64's "a factor shared by two orders' denominators can be an order artefact" gets its first mechanism
  (a syzygy avoiding the columns both orders omit); K67 may note that the residual of X38's sections on any plane lies
  on Fq and the special lines, and that the h-degree of the plane certificates is about 1600.
- `knowledge/attempts.md`, (AX)(i), "Not tried": "X38's certificate route on another plane or over F_p(h0)" becomes
  "on another plane: cost and residual predicted (M69 PRIOR_ART.md); over F_p(h0): walled by size".

## If the user still wants a second plane (not recommended)

Kind: deciding, not exploration; Opus max on cores 8-11 for preparation, then one cluster campaign; decided with the
user. Question: (AX)(i) at nominal stage 11 on the plane h0 = c (c = 1 or 5), g0 s0 != 0, mod 2147483647 and
2147483629. Plan, all of it X38's (`swarm/X38/cluster/README.md`, `plane_campaign.sh`, `campaign.py`, `closure.py`)
with the plane changed (the scripts fix h = 3 in several places: `probe.convert` calls in `campaign.prepare` and the
bootstrap line, `closure.py --vertical 6 -12`; a lane must parametrise them and replay X38's h0 = 3 controls first):
- certificates: the three orders, about 1420 vertical lines each per prime (degrees equal to h0 = 3's, measured),
  about 83 core-h of sampling plus 9 core-h of resultants, as X38;
- predicted residual: the conic 48 g s = (g - 8c)(g + 14c) cut by B (about 2300 points), the lines g = 0, s = 0
  (guards), g = 2c and g = -4c (predicted full-support rank drops, as measured at g = 6, -12 on h0 = 3), and possibly
  isolated triple points such as X38's (-48, 0); the lane must still compute the resultants and classify the
  residual, not assume it;
- closure: CORE10 at stage 10 on the lines (c, 2c, t), (c, -4c, t) at both primes (seconds, `swarm/X38/prior/
  wline10.py`); the parametrised conic with M60's stage-11 core and Kummer weights (4, 2, 6, 4, 10) by
  `swarm/X38/conic_final.py` adapted to c (about 15 min per prime, peak 1.3 GB; X38 ran it under a 6 GB limit); any
  isolated point by a point run.
What we learn if it works: one more plane mod p, and the prediction confirmed. If it fails (a residual off the
predicted set, or a non-unit): a genuine new piece of the certificate's bad locus to classify, or a candidate jet.
Either way nothing about Z beyond that plane: Z is not known to lie in finitely many planes, so the plane route does
not converge to Theorem 1. Standards: `rules/COMMON.md`; K39-K40 (msolve inputs through `qslib.msolve.write_input`
and lint), K57 (second engine: e50 or CORE10 at stage 10 on sample conic points, as X38's referee did), K37, K67,
K69 (every cited output in git). Required reading: PRIOR_ART.md's list.
