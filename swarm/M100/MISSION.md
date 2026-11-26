Last updated 2026-11-26 13:08 by the prior-art check of M100 (Claude Opus 5.5)

# M100: brief (U38, why stage 9 is square in both sectors)

## Recommendation: no lane; a short referee instead

The prior-art check answered the question as far as it can be answered (`PRIOR_ART.md` Sec. 2-3).
- The squareness in both sectors is the arithmetic of four known counts: the per-level index n + 5 split by the
  half-turn, C(L-2, 2) conditions split by the parity of b + c, and 5 even and 4 odd free directions at every stage.
- Each sector's excess is a cubic in the stage. Both cubics vanish at stage 9, and eps_e - eps_o = (L - 9)/2 at odd L.
- The two equalities are therefore one fact at stage 9 only, and only arithmetically: on g = 0 the even sector is
  overdetermined by one while the odd sector stays square.
- The model's predictions held out of sample at stages 10-12 in both sectors and on five strata (CLAIM, exact mod p).
- Nothing points to an index-theoretic or variational mechanism beyond the count, and no decision depends on one.

The orchestrator proposed an exploration lane. I do not agree: a lane would restate the count with proofs or look for
a structure that the g = 0 decoupling and the stage-by-stage excess argue against.

**For the referee** (Opus, fresh context; can be batched with M101's and M102's referees; about an hour):
1. Rerun `swarm/M100/prior/counts.py` on a second slice and prime. Example:
   `swarm/sw run M100 swarm/M100/prior/counts.py 65519 11 2 -3 5`, then g = 0 with `0 0 0 ph,ps`. Check that the
   ranks match the printed predictions.
2. Check the formulas K_e, K_o, C_e, C_o and the cubics of `PRIOR_ART.md` Sec. 3 item 1 by hand. Check the parity
   identity (cumulative C_e = C_o at odd L) and eps_e - eps_o = (L - 9)/2.
3. Grade Sec. 3 item 2 ("one fact" as arithmetic; the g = 0 decoupling) and item 3 (the candidates).
4. Graph/ledger: U38 to "explained as a count; not to be carried over". A possible side fact: "Counts of M40's model
   per sector at stages 4-12" (CLAIM, one engine). A line in K9's "a count that worked".

## Fallback brief (only if the user wants a lane anyway)

- **Kind:** exploration (no required result). **Model:** Fable (explanatory). **Cores:** 0-3. No cluster needed.
- **Question.** Make the count of `PRIOR_ART.md` a lemma for every stage L >= 9, in both sectors. The free directions
  should follow from X39's canonical image (eaaacfba) and from the first-generation transfer having no z. Extend the
  count to (AX_p), which needs both sectors of a pressure model at an axis-type point, and to (AX0) in its own
  parameters (h, s, g_1). Look for a reason why the integer root of the cubics is 9.
- **Known:** everything in `PRIOR_ART.md` Sec. 1-3. Do not redo the stage 9-12 rank measurements.
- **If it works:** a proved count lemma, and the first excess stage of (AX_p) predicted before any run (useful for
  K7's "plan stage L+1"). **If it fails:** the count stays a measured pattern; nothing in (i) changes.
- **Required reading:** `PRIOR_ART.md` Sec. 6.
- **Standards:** `rules/COMMON.md`. Counts are expected dimensions (K9); ranks at random points are CLAIM.
- **Limits:** none beyond the rules. Stop when the lemma is written or the (AX_p) model turns out to need a new engine
  (then report its size).
