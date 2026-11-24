Last updated 2026-11-24 17:14 by the orchestrator (Claude Opus 5.5)

# Round 11: lanes

Status: in preparation while round 10 closes (the user, 24 Nov). Opens when round 10's close is done
(`rules/ORCH.md`, "A round's life"); the open items carried over from round 10 are added then.

## Planned lanes

- **M86 (planned; the user, 24 Nov): follow-up of M85 on the line g0 = 6 at 65521.** Put in the nine cluster answers
  that decide the class t = 3 mod v: CERTP utP and vtP (3 must not be a root of D), RADP utP and vtP ("over t0 = 3:
  1"), FRECON3 utT, FRECON nr2wt, FRECON2 nr3wt, a2vwt and Z2 (all at 65521; job IDs: `grep 'M85/'
  rounds/R10/JOBS.md`). While they run: Lemma R with lengths instead of reducedness (R10 IDEAS I66), the fallback if
  RADP answers 0 (that means "Lemma R does not apply", not an obstruction). Brief from `swarm/M85/result.md` Sec. 6
  plus `swarm/M85/REVIEW.md` Open ends 1-2; facts 2e47fe33, cec55bc5, 3bf648c8 (the line g0 = 6; part of 80ed3538).
  Kind: target lane (deliverable: item 3 decided, CLAIM at one prime, the decisive mod-p step also at 65519). Model:
  Fable or Opus (orchestrator's choice), effort xhigh. The D_ell shortcut (I69) does not work within a one-prime
  method.
- **M87 (planned; the user, 24 Nov): Route C for (AX)(i): is the failure set Z finite?** (`rounds/R10/STRATEGY_i.md`,
  Route C). Generic validity (fc3ae9bc) puts Z in a proper Zariski-closed set; if a plane h0 = c carries no failing
  jet and no failing jet escapes to its boundary, no component of Z dominates the h0-axis, and likewise for g0 and s0,
  so Z is finite and Theorem 1 holds off finitely many crossing data. Inputs: the plane h0 = 3 decided at stage 11 mod
  p (97c10cc1, CLAIM); the edges s0 -> 0 (escape regimes, K78), g0 -> 0 and infinity (R11 I56); lifting mod-p UNITs to
  characteristic 0 with the thick-boundary and family-form lemmas (cec55bc5, 2e47fe33; R11 I67). First test (one
  hour): the leading-order systems of stage 11 along rays to g0 -> 0 and to infinity on h0 = 3. STRATEGY_i set two
  preconditions, both met now: M81's arcs show which edge matters (g -> 0, U28) and M83/M85 show the escape strata are
  tractable on a line. Prior-art check first. Model: Fable or Opus, effort xhigh.
- **M88 (planned; the user, 24 Nov): (AX)(i) on planes by weighted F4 on the cluster** (K63's trigger, R11 I39;
  `rounds/R10/STRATEGY_i.md`, Route D's pricing step). The weighted order that closed (ii-a)'s chart AN plane
  (M61/IIA10W, M84) was never tried for (i): run CORE10 (or E_T's ET0 at h0 = 0, I39) on a plane with msolve master
  and the DMTCP checkpointing driver, both primes, cross-checked with 0.11.0. Feeds M87 (a second decided plane) and
  prices Route D. Mostly cluster work: a pipeline lane. Prior-art check first (K63, K70, M70's ET runs, X38's plane h0
  = 3). Model: Opus, effort xhigh.

## Lanes

| ID | Question | Model, cores | Started | State |
|---|---|---|---|---|
