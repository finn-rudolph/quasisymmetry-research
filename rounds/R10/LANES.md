Last updated 2026-11-22 14:16 by the orchestrator (Claude Opus 5.5)

# Round 10: lanes

Status: opened 22 Nov after round 9's close. Agreed with the user (22 Nov 10:25): understanding first, aimed at (i) on
Z. Prior-art checks done, no lane launched: M68 (stage-9 cover: monodromy S_536, does not carry Z), M69 (X38's conic: an
artefact), X41 (tangent cone: local only; re-aimed brief kept). Ended, referee running: M70 (E_T as the container of (i)'s
failure set; its seven cluster jobs run); M71 (trust base: M25's line system read to proof level
where Theorem 1 uses it; narrower scope plus Fact E in full; 7a77245e to be split; the user, 22 Nov). Running: the prior-art check of M72 (the (ii-a)
first target exactly over Q by K67; the user, 22 Nov, after M61's 65521 answer). Paused, carried
over from round 9: M61 (waiting for M61/IIA10W). Cluster jobs: `JOBS.md`. Process: `rules/`. Round 9's record:
`rounds/R9/RESULTS.md` (reviewed: `rounds/R9/RESULTS_REVIEW.md`).

## Open items from round 9 (the user decides which become lanes)

What a nonexistence proof for an elliptic axis still needs: `rounds/R9/RESULTS.md` Sec. 1 and 4; ideas and the
ledger of unexplained regularities: `IDEAS.md` (carried entries keep their round-9 numbers; map at its top).

### A. Finishing round 9's work (no new lane)

1. (ii-a) first target, chart AN on the (h0, g0)-plane mod p: M61's cluster request M61/IIA10W; then M61 resumes
   (`swarm/M61/NOTES.md`, RESUME HERE) and is refereed (I12, I13).

### B. Candidate exploration lanes (the round-9 IDEAS review's shortlist; details in `IDEAS.md`)

1. I27 with U8, U15: closure at singular crossing fibres (s0 = 0, h0 = 0, non-reduced fibres): the one place where
   closure can still add a necessary condition; first test in seconds.
2. I3 with U2, U15: tangent cone along the symmetric family: exact over Q, never tried; first test under an hour.
3. U13 with I25(a): answered by M69's prior-art check (an artefact of two certificate orders; I25(c) walled by size).
4. I31 with I32, U12: Y' from H exactly (Theorem G): hours.
5. I26 with U11: where the jet-dependent fifth functional F5 sits in the contact derivative (explains rather than
   decides; M67's census suggests (i) may not need F5).

### C. Housekeeping (small)

- Restate (AX0) and Theorem A0 at stage 10 in `swarm/M34/theorem.md` (stage 9 is false, M48).

### D. Open questions unchanged (Q3-Q9; facts with status open in the knowledge graph)

As in `rounds/R9/LANES.md` D; current list: `swarm/sw facts render --index --open`.

## Lanes

Next free IDs: M73 (Claude), X42 (Codex).

| ID | Question | Model, cores | Started | State |
|---|---|---|---|---|
| M61 | (round 9) B2: (ii-a) first target, chart AN on the whole (h0, g0)-plane mod p by weighted F4 (I12); g0 = 6 at two primes; one cluster request (`swarm/M61/MISSION.md`; row in `rounds/R9/LANES.md`) | Opus max, cores 0-3 | 21 Nov 09:26 | paused since 21 Nov 14:55 until M61/IIA10W answers (NOTES.md RESUME HERE) |
| M70 | I34: E_T as the container of (i)'s failure set: the exact odd core (rank C <= 26, N), E_T on a line then a plane mod p (gate; one cluster request if the line works locally and the plane does not fit in 6 GB), what this says about Z (`swarm/M70/MISSION.md`) | Opus max, cores 4-7 | 22 Nov 12:44 | ended 14:03; exact odd and even cores, rank C <= 26, K45 closed on hgs != 0; E_T degree >= 126 (CLAIM); local F4 walls; seven cluster jobs run; referee running |
| M71 | Trust base of Theorem 1: M25's line system read to proof level where Theorem 1 uses it (Lemma 1, the harmonic expansion, Lemma 3, the (L13) polynomials symbolically in a second engine), Fact E in full; verdict table per step and the split of 7a77245e (`swarm/M71/MISSION.md`) | Opus max, cores 8-11 | 22 Nov 13:31 | ended 14:15; every M25 step Theorem 1 uses proved (hand + exact symbolic identities in a second engine), Fact E in full, no gap; referee running |
