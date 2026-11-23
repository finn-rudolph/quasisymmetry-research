Last updated 2026-11-23 18:20 by the prior-art checker of M83 (Claude Opus 5.5)

# M83: from the mod-p UNIT of the (ii-a) first target to a proof: the escape at infinity and the strata of bad reduction

You are lane M83 (Claude Fable, maximum effort). Rules: `rules/COMMON.md`, `rules/LANE.md`.

Cores 12-15 (`swarm/.state/M83.cores`), 3 GB per process (msolve: a 3 GB cgroup cap, `systemd-run --user --scope -q
-p MemoryMax=3G -p MemorySwapMax=0`, because it reserves more virtual memory than `ulimit -v` allows; see
`prior/dest_sample.py`). Kind: **structural lane** (proofs, with finite mod-p checks). **Time budget: 150 minutes, until 20:55**
(`rules/LANE.md` item 7), checkpoint at about 75 minutes: by then the gate below must be answered in `NOTES.md`.

## The question

Fact f55883cb, the (ii-a) first target: for all (h0, g0) with g0 != 0, no stage-10 jet with s0 = 0 and nr2 != 0. It
is a UNIT mod 65521 on the whole plane (M52's chart B at 65521 and 65519; M61's chart AN at 65521, unrefereed; 65519
running) and on the guard lines. **Can that UNIT be made a proof?** A UNIT mod p excludes every characteristic-0 jet
that is p-integral over a p-integral parameter point with unit guards; the proof has to show that no failing jet can
hide anywhere else. The prior-art check (`PRIOR_ART.md`, read it first) made the list of strata (its Sec. 4) and
measured, on the line g0 = 6 mod 65521, where the escaping sheets of the stage-9 cover go and whether the stage-10
rows exclude them there. What is left is the question this lane answers: **is the escape at infinity closable by mod-p
checks at one prime, uniformly over the plane, and what else blocks a proof?**

## Known (pointers, not to redo)

- The 338-sheeted stage-9 cover V9 (M52's chart N, ratio form, inverse row) is not finite over the plane: drops at
  ~10 % of the points of a line mod 101, confirmed by a second engine in M52's own record (`PRIOR_ART.md` Sec. 3.1).
- On g0 = 6 mod 65521 (`PRIOR_ART.md` Sec. 3.2, `prior/runs/recon_top_g6_p65521.txt`): most escaping sheets go to raw
  infinity (a2v, a3v -> oo), with pole-order vectors (a2v, a3v, s1v/nr2, nr2, nr3/nr2) such as (2, 4, 1, 1, 2),
  (2, 4, 1, 0, 2) on g0 = 2h0, (1, 2, 1, 0, 1) on g0 = h0, 3h0, (4, 6, 2, 2, 2), (3, 6, 2, 1, 3); the others tend to
  nr2 = 0 with finite raw coordinates. g0 = h0, 2h0, 3h0, 5g0 = 12h0 are drop lines in characteristic 0.
- Escape exclusion (`PRIOR_ART.md` Sec. 3.3, `prior/runs/local_tests_g6_p65521.txt`): the stage-10 top forms exclude
  three places; M46's Lemma E with L0 = 0 (the stage-10 rows generate the reduced boundary ideal on the torus of the
  weighted chart) closes five more and the two raw-finite places tested; **at h0 = 31962 (weights (4, 6, 2, 2, 2))
  L0 > 0 on a 2-dimensional part of the torus boundary**: not closed.
- The panel's integrality lemma assumes a complete intersection; chart N's stage-9 system is not one, and equal lengths
  alone do not give integrality (counterexample in `PRIOR_ART.md` Sec. 3.4).
- Rigidity along L: 5dcb6653 (stage 11, exact over Q), b1f6d4ba (stage 10 on X41's chart, mod 65521 and 65519, CLAIM),
  a2ecf21b (stage 9 fails on a curve).
- Tools: `prior/` (sampler, reconstruction with Newton polygons, initial forms, Lemma E test, blow-up chart of L);
  `swarm/M72/prior/chart72.py` (chart systems on lines, `--stage 9|10`, `--json`); `swarm/M52/work/core_iia_L10_nr2_top_allow.json`
  (the core over Q); M46's `theorem.md` Sec. 1-2 and M49's dual-space checker for lengths (K53, K56).

## What is wanted (in this order)

1. **Gate (by the checkpoint).** Decide the place h0 = 31962 on g0 = 6 mod 65521: does an escaping sheet actually land
   in the set where L0 > 0 (find its limit point: Puiseux or Newton iteration in the weighted chart; or show the L0 > 0
   set is in the boundary of another chart where L0 = 0); if it does, what is the length there and is the obstruction
   real at the ideal level (Lemma E with L0 >= 1 needs a generic lower bound, K53/K56). Then: is the L0 > 0 direction
   tied to one component of the drop locus (which; its degree) or generic? Answer in `NOTES.md` with the evidence. If
   it is a real obstruction on a component of high degree, that is the lane's answer: stop, write `result.md`.
2. **The two lemmas, for a referee** (in `theorem.md`): (a) the integrality lemma in a correct form for chart N
   (a complete-intersection subsystem with preserved length, or another flatness argument), with its exact hypotheses;
   (b) Lemma E over the mixed-characteristic base Spec Z_(p)[h0, g0] with L0 = 0, including what the flatness of the
   boundary family requires and how to check it from the top forms alone.
3. **Completeness of the escape directions**: on one line, every escape place (over F_p and its extensions; recon.py
   gives them), its pole-order vectors per sheet group, the chart, and the L0 test; then an argument (or a fan of charts)
   that these are all directions in which a p-adic sheet can escape over any point of the drop locus, not only the
   ones met on the line; and how an open condition at the generic point of each component is completed at its special
   points.
4. **The other strata** (`PRIOR_ART.md` Sec. 4), as far as time allows, each with what closes it or the finite check
   that would: (b) rigidity mod 65521 at stage 10 on the five lines outside X41's chart and the mod-p form of
   5dcb6653; (b') T3's identity; (c1) parameter infinity; (c2) g0 = 0 mod p; (c3) the guard-line UNITs and their
   coordinates.

Stop criterion: a proof skeleton in which every stratum is closed or reduced to named finite mod-p checks, or the
stratum that blocks it, with the reason and scope.

## What we learn

If it works: the first target becomes provable from the existing mod-p computations plus finite local checks, at
one prime, with no certificate over Q (M72 measured those as walled at stage 10; M82 prices stage 11), and Theorem 1
gets (ii) on D_ell. The same tools (Lemma E over Z_(p), the escape-direction census) would carry to (i)'s Route C. If
it fails: the blocking stratum, named, is the price of a p-adic proof, and (ii-a) stays CLAIM mod p (two primes once
65519 answers) unless a certificate route opens.

## A map (follow a better route if you see one, and say why in `NOTES.md`)

- At h0 = 31962: the single escaping sheet's expansion in eps = t - t0 (pole orders known) in the chart x_i = y_i
  tau^(-w_i); its limit point; L0 there; other charts of the same weighted blow-up; the stage-10 rows' next-order terms.
- Escape census: `prior/dest_sample.py` + `prior/recon.py` on a second line (a generic one, e.g. M72's l1) and over the
  non-rational places of g0 = 6 (F_q = F_p[t]/(q)); pair the slopes of several coordinates per sheet with a separating
  form when a place has several sheet groups (5g0 = 12h0 has two).
- Flatness of a boundary family: compare the radical of the top forms over F_p(h0, g0) (or Q(h0, g0)) with its
  specialisation at a drop point (Hilbert polynomial), K59 for the specialisation.

## Standards

Evidence words of `rules/COMMON.md`. A lemma is proved only with a complete written proof; a mod-p check at a point or
on a line is a CLAIM about that point or line (K20); "closed at the generic point of a component" needs the special
points listed. K53 (with M46 Lemma E's hypotheses verbatim), K56, K19, K59, K75 in full. Decisive checks (an L0 value
that closes or opens a stratum) by two independent computations (another chart, or Singular local standard basis
against truncated Macaulay duals). Tool pitfalls: `knowledge/INDEX.md`; Singular 4.4.1's `sat` (elim.lib) returns an
ideal, older versions a list (`prior/lengthE.py` handles both); a positive-dimensional raw ideal with L inside is slow in Singular (use
the blow-up charts of L, `prior/README.txt`).

## Limits

Write only inside `swarm/M83/`; import `prior/` and other lanes' scripts by path or copy them. Regenerable outputs into
`swarm/M83/scratch/`; logs `.txt`, nothing over 2 MB. One heavy process at a time. Cluster requests through
`swarm/sw ask` (`rules/LANE.md`) only if a plane-sized mod-p check is the last step of a skeleton. Not in this lane:
certificates over Q (M82), new UNIT runs on the plane, a third prime, (i), stage 12.

## Required reading

This file; `PRIOR_ART.md` and `prior/README.txt`; `rounds/R10/STRATEGY_i.md` Part II (Sec. 6-8, Sec. 9 T2-T5);
`rounds/R10/panel/answer_fable.md` Sec. 1; `swarm/M46/theorem.md` Sec. 1-2; `swarm/M49/REVIEW.md` verdicts 1-4;
K53, K56, K75, K77, K78, K80 in full; facts f55883cb, b9112a7a, ae723db4, 5dcb6653, b1f6d4ba, eae5508f, a2ecf21b,
ae63ff29; `swarm/M52/result.md` Sec. 1-2; `swarm/M61/result.md`; `swarm/M72/PRIOR_ART.md`;
`swarm/X41/guard_zero_finite.md`; `swarm/M80/theorem.md` Sec. 1; `knowledge/attempts.md` "(AX)(ii-a) first target".
