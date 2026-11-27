Last updated 2026-11-26 23:37 by the orchestrator (Claude Opus 5.5): copied from swarm/M107/MISSION.md for launch (the user)

**Your ID is X47** (Astra; launched 2026-11-26 23:37 on cores 4-7). This brief was written by the prior-art check M107; its files stay in `swarm/M107/`.


# (AX0)(i) at stage 10 over Q by the one-prime lift (R11 I101; brief of prior-art check M107)

- **Kind:** target lane, structural.
- **Model:** Astra (Codex, `gpt-6.2-astra`), xhigh.
- **Cores:** 4-7.
- **Your ID** is the one you were launched with (an X number). Your directory is `swarm/<ID>/`. The prior-art files
  stay in `swarm/M107/` (read them; do not edit them).
- No time limit. Rules: `rules/COMMON.md` and `rules/LANE.md`.

**How to work: structure first, computation second, the cluster last.**
- The user's standing instruction for this lane: look for structure, not for big jobs. Before any cluster request,
  look for the identity or valuation argument that decides the stratum by hand, or by a small exact computation on
  the workstation (seconds to minutes, at most 3 GB):
  - a Newton polygon or initial-form argument;
  - a weighted blow-up whose new boundary is empty mod p;
  - an adapted chart;
  - a factorisation that shows why the rows vanish where they do.
- Then use the cluster as `rules/LANE.md` (Cluster requests) says: to choose a direction, or to settle what must be
  computed. Once you have looked for structure, never spend time fitting a run into the workstation's limits:
  requests of tens or a hundred GB are essentially free. Ask for the smallest run that answers the question (running
  jobs share a 4 TB memory cap per user).
- A unit that "does not fit" is first a question about the chart, not about memory.

## The question

Prove over Q that every algebraic (AX0) stage-10 jet has s = 0. This is fact ea4faafd, Theorem A0's only open input
(881d8f5d; (AX0)(ii) is exact, ec5ecdc5). The domain is s g1 != 0, in model J (X29's exporter driven as in M34 and
M48), in two pieces:
- **(A) h s g1 != 0.** M48's core: 17 rows in (k3v1, k3v3, k4v4) over the parameters (h, s, g1). It is equivalent
  to the raw system there (monomial pivots, `swarm/M48/REVIEW.md` verdict 1). It is `[1]` mod 65521 and 65519 with
  h s g1 inverted (ec049f39 and 43c16443, joined by M83's Lemma S: `swarm/M83/theorem.md` Sec. 0).
- **(B) h = 0, s g1 != 0.** M48's native h = 0 core: 57 rows in 11 unknowns over (s, g1); `[1]` mod both primes
  (d5c9a75c).

A `[1]` mod p excludes only the jets that are integral at a place above p with the guards units. The lift has to
exclude the rest, at one prime (65521), stratum by stratum (K84).

## What is known (read `swarm/M107/PRIOR_ART.md` first: it is your measured starting point)

- **The core over Q exists and is small** (T1). `swarm/M107/prior/coreq107.py` builds it in 24 s:
  - numerators of at most 36 bits, denominators of at most 47 bits, built from the primes 2, 3, 5, 7, 13, 37, 151;
  - reduced mod 65521 it is the mod-p core row for row;
  - the pivots are rational constants times s, h, s g1 or h s g1.
- **The lifting lemmas are proved** (K84):
  - Lemma U, Lemma N and Corollary T (cec55bc5); Lemma V/V' (`swarm/M83/theorem.md` Sec. 4, 6);
  - the family form: Proposition F, Lemma C', Lemma G'', Proposition P (2e47fe33, `swarm/M85/theorem.md` Sec. 1);
  - Theorem L and the transfer (0ccb5a02, 0a191581, `swarm/M86/theorem.md` Sec. 1-2).
- **Jet infinity over the parameter torus is closed at p = 65521** (T3, T7; an exact check, not yet refereed).
  - Weighting (5, 1, 4) of (k3v1, k3v3, k4v4); two charts are empty; one unit of order 5 with D = 1.
  - Its basis over Q: 64 elements, 778 coefficients of at most 72 bits.
  - Lemma G'''s hypotheses were checked exactly in Singular in 18 s, and (T1f) by two engines.
  - Redo it (`bash swarm/M107/prior/rerun.sh`, about 8 min) and write its proof.
- **The s-edge at finite core coordinates** (T6, T8): order 4, D = 1; basis over Q from 19 primes (46610
  coefficients, at most 455 bits). Its exact check in Singular over Q did not finish in 23 min
  (`swarm/M107/prior/runs/s_edge_overQ.txt`): find a cheaper verification, or run it on one cluster core for
  hours.
- **Open strata, measured mod p** (T4-T6):
  - the h-edge: order 6, with two planes k3v3 = c_i(s, g1) of boundary over each face point;
  - the g1-edge: order 2 at points, but D != 1 over the (h, s)-torus, so the order jumps on some curve;
  - the corners: every core row vanishes identically on h = s = 0, and the corner units exceed 2 GB as posed;
  - jet infinity over the faces;
  - parameter infinity mixed with jet infinity. Single parameters at infinity are empty at finite coordinates.
- **Ruled out or ranked lower** (`swarm/M107/PRIOR_ART.md` Sec. 6):
  - direct Groebner over Q: one line over Q did not finish in 560 s, against 4 s mod p;
  - msolve's characteristic-0 mode and Singular's modStd do not prove a `[1]`;
  - a census of more primes proves nothing;
  - K67 with g1 as an unknown (route 2) and I92 (route 3) are the fallbacks.

## Structural leads to try before anything large

1. **The corner h = s = 0.** Every row lies in (h, s), and none is divisible by a monomial.
   - Expand each row in (h, s) and take its initial form for each weight direction (alpha, beta) of a weighted
     blow-up of {h = s = 0} (Lemma V'). There are finitely many directions, read off the rows' Newton polygons in
     (h, s).
   - If, for every direction, the exceptional divisor's ideal mod p is (1) (k's and g1 integral, g1 a unit), the
     corner costs nothing: no characteristic-0 input (M83 Sec. 6 (iii)).
   - If some direction leaves a divisor, that divisor is the unit: usually of lower order and with fewer parameters.
   - The same for (h, g1), (s, g1) and (h, s, g1).
2. **The h-edge.** Over each point of the face the boundary is k3v3 = c_i(s, g1) with k3v1, k4v4 free. So the
   h^0-parts of the rows depend on k3v3 only.
   - Find what the next h-orders impose on k3v1 and k4v4 (a Newton polygon in h with the k's): a valuation argument
     may force a jet that tends to h = 0 onto a stratum that is already empty mod p, as I98's argument does for M93's
     g0-edge (`swarm/X45/PRIOR_ART.md` Sec. 1).
   - Compare with M48's native h = 0 core: is there an elimination whose pivots are units near h = 0?
3. **The g1-edge.** g1 = 0 is (AX0_2), which is exact over Q for h s != 0 (946b76e8).
   - Find the curve where the order jumps (a D(h, s) certificate, Lemma C' with two parameters) and see whether it
     is a known locus.
   - Find the least uniform k with D = 1.
   - Ask whether the (AX0_2) rows give a chart at g1 = 0 in which the edge is empty mod 65521.
4. **Jet infinity over the faces.** Rerun T3's unit with one parameter no longer inverted (minutes). If D stays 1,
   the corners of jet infinity with the faces close the same way.
5. **Piece (B).** First check whether stage 9 already suffices at h = 0 in model J (M40's model says so mod p,
   c4630cbc). Then either:
   - K65's line certificate (`swarm/M53/cert_line.py`) on the s-line with g1 an unknown under a guard;
   - or the one-prime lift of the native h = 0 core.

## What is wanted

1. **`theorem.md`:** the cover of piece (A) at p = 65521, as `swarm/M83/theorem.md` Sec. 6 (table form).
   - It lists every stratum of an algebraic counterexample at a place above p:
     - (X) jet infinity;
     - (E) faces and corners with h, s or g1 in the maximal ideal;
     - (P) parameter infinity;
     - their mixed strata.
   - For each stratum, how it closes. One of:
     - an empty chart or divisor mod p;
     - a unit with its (T1f) certificate (its D) and its (T2f): Lemma G'' with a basis over Q reconstructed and
       checked exactly ((G'0)-(G'3), e.g. with `swarm/M107/prior/verify107.py`), or Theorem L, or Proposition K;
     - a written valuation argument.
2. **Piece (B) over Q** (lead 5).
3. **The inputs, recorded:** the hashes of the exact rows you use, and the UNIT at 65521 that the lift rests on.
4. **If the lift stalls:** a residual list. For each open stratum give what was tried (structure first), the order,
   the mod-p size, and a cluster request only if the request rule above is met. Also give route 2's first test: one
   K65 line certificate of (A) with g1 an unknown, about an hour locally.

## What we learn

- **If it works:** (AX0)(i) holds over Q, exact relative to model J and to the mod-p UNIT at 65521. Theorem A0
  becomes unconditional. It would be the project's first complete lift of a multi-parameter mod-p UNIT. It would also
  give I67 a real price for (AX)(i) (M93, X43): which strata cost what, and whether degenerate corners yield to
  blow-ups and valuation arguments rather than memory.
- **If it fails:** we learn where a degenerate chart walls a one-prime lift even on a small system. That bears on
  M93's g0-edge and on X43's guard walls, and decides between route 2 and stopping.

## Standards

- `rules/COMMON.md`, plus these:
  - A stratum is **closed** only with one of: an empty chart or divisor mod p (computed), a (T1f) certificate mod p
    together with an exact (T2f) over Q, or a written proof.
  - A stable but unverified reconstruction is CLAIM.
  - Every basis over Q is checked at p itself: no denominator divisible by 65521, and the leading ideal mod p agrees.
- Decisive steps get a second engine where feasible (e.g. msolve and Singular for (T1f); two independent reduction
  checks for (G'2)).
- msolve inputs go through `qslib.msolve.write_input` and are linted.
  - Kummer weights are free extensions (K70, 7ec0b7a5). Never weight solve mode.
  - Cluster requests state their weights (`rules/CLUSTER.md`, "Weights"; guard weight 4 by default; the line check
    above 128G).

## Required reading

- `swarm/M107/PRIOR_ART.md` (all of it) and `swarm/M107/prior/README.txt`.
- K84, K65, K67, K70, K59, K23 (`knowledge/methods.md`).
- Facts cec55bc5, 2e47fe33, 0ccb5a02, 0a191581, ea4faafd, ec049f39, 43c16443, d5c9a75c, 946b76e8, 7ec0b7a5
  (`swarm/sw facts show <id>`).
- `swarm/M83/theorem.md` Sec. 1-6; `swarm/M85/theorem.md` Sec. 1; `swarm/M86/theorem.md` Sec. 1-2.
- `swarm/M93/PRIOR_ART.md`, and `rounds/R11/JOBS.md` (the M93/GATE rows: what "too large" looked like there).
- `swarm/X45/PRIOR_ART.md` Sec. 0-1: a valuation argument replacing a unit.
- `swarm/M48/j48.py`; `swarm/M48/REVIEW.md` verdicts 1-2 and 6; `swarm/M106/REVIEW.md` verdicts 1-7.

## Limits and stop

- **Stop when:**
  - pieces (A) and (B) are closed;
  - or a stratum resists every chart, blow-up and valuation argument you can find: post `DEAD` with its exact scope
    and leave the residual list;
  - or the context is nearly used up.
- Pause for cluster answers as `rules/LANE.md` says.
- **Overlap.** X45 (cores 0-3; M93's g0-edge, I83/I98) uses the same lemmas on another system: read its files if
  useful, never edit them. Write only in `swarm/<ID>/`.
