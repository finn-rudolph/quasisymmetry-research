Last updated 2026-11-20 14:16 by the graph migration agent (Claude Opus 5.5)

# Knowledge base: archive of superseded entries

Entries and statements of entries that later work superseded, each with what superseded it and where. Kept so that no
lesson is lost; do not plan from them. Live lessons: `knowledge/INDEX.md`. Numbers merged into other entries (K51 ->
K23, K52 -> K24) are listed in the index; their text lives on in the target entry.

## Archived entries

### K41. Generic validity of (AX)(i) by properness at a slice: blocked at one orbit at infinity
- Superseded by: M46 Theorem 1 and Lemma E (everything at infinity over p0 except O* cleared without weights) and M49's
  certificate for condition (O) at O* (K53, K56); with M43's exact slice and M50's second engine, generic validity of
  (AX)(i) at stage 10 is proved, computer-assisted, relative to qexp and CORE10 ([[fc3ae9bc|(AX)(i) generic validity]];
  `swarm/M46/REVIEW.md`, `swarm/M49/REVIEW.md`, `swarm/M50/REVIEW.md`). The dead end itself is in `attempts.md`,
  (AX)(i), line M42.
- Lesson (as of 19 Nov): "(i) off a proper algebraic set" follows from the exact slice p0 plus properness of the
  stage-10 family over p0 (M42 Lemma 1). That hypothesis is equivalent to "p0 is not in the closure of E", and checking
  it needs ideal elements polynomial in (h0, g0, s0). In the coordinates (s1, s2, nr2, nr3, ni2), the B-faces
  (B = (2, 4, 1, 3, 2)) of the core vanish on two 2-dimensional cones for every p. So weighted and toric (BKK) closures
  fail, and syzygy rounds at p0 leave one orbit O* (stage 10: two rounds). Do not brief more weight scans or MV
  reformulations. The live route is a local analysis at O* with p-dependence.
- Scope: the B-face structure is exact for all p; the weights {1..5}^5 (and {1..6}^5 with u = s1 + ni2) and the rounds
  are mod p at p0 (some at three more points). Not shown: that the closure of X10 (not X9) meets O* over p0.
- Evidence: exact (B-faces) / CLAIM mod p (rest). Source: M42 `theorem.md` Sec. 2-3, `REVIEW.md`; added 2026-11-18 by
  the referee of M42.
- Later additions before it was superseded: M43 Lemma 2 (reduction to stage 9) and an exact local residual lemma clear
  smooth persistent boundary curves (C5 in 10 s); round 1 fails at five pieces (z_axis, O*, z6, C1, z5), and O* is not
  the h0 = s0 sink (K47). M46: with the symbolic stage-10 core everything at infinity over p0 except O* is cleared
  without weights (Lemmas R, E); at O*, (b10) is the single condition (O); do not brief weighted regimes at O*.
- Still valid as a negative: weighted, toric and syzygy closures do not reach O*; use the local length (K53) instead.

## Superseded statements of live entries

Statements that the migration of 20 Nov removed from entries that stay live (the entry was rewritten to the current
lesson; the old text is in git, `KNOWLEDGE.md` as of commit 1bb08c2).

- K7, title "Isolated exceptional parameters at the first deciding stage" and "failed for ALL parameters at stage L on
  a finite set of parameter values": superseded by M48 ((AX0)(i) fails at stage 9 on a curve), M41 ((AX)(i) on h0 = 0,
  apparently a curve) and M47 (pressure, chart B: 100 of 101 points of a line). K7 now says "a finite set, a curve or
  almost a whole line".
- K28, "Real zeros of det M: open": superseded by K66 (M56: certified real zeros of det S on (h, g) = (1, 6); real
  transversal rigidity is false; (R_A) over R open).
- K42, "A full symbolic stage-10 core needs more than 3 GB": superseded by K58 (113 s, 0.13 GB in Singular over
  Q(h0, g0, s0), M50) and CORE10 (cluster, 3 min, 1.8 GB).
- K48, "It is injective on generic Solov'ev tori": an overstatement (M45 REVIEW, Error 2): shown only for 2 <= k <= 9
  at s = 1/4, c = 2, numerically.
- K63, "the unsplit core (Q = 0 plus Q != 0) fails already on a coordinate line where Q = 0 takes 7 s": an artefact of
  DRL; in a weighted order (K70) the unsplit CORE10 decides (t, -7, 2) in 15 s and a generic line in 71 s (M60
  referee). Its "Reopen if" named a job ID; now the request M48/C10SYM.
- K62, "the stage-10 use is CLAIM until G4's check passes": G4 printed CHECK OK at both primes (job log, unrefereed);
  still CLAIM.
- K53, "All of infinity over p0 is cleared, given (c)": restated as "relative to qexp and CORE10" after M50 (second
  engine) and the round-8 RESULTS review (item 3).
