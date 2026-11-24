Last updated 2026-11-24 16:42 by the orchestrator (Claude Opus 5.5)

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

## Lanes

| ID | Question | Model, cores | Started | State |
|---|---|---|---|---|
