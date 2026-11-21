Last updated 2026-11-20 20:51 by the orchestrator (Claude Opus 5.5)

# Round 9: lanes

Status: opened 20 Nov 09:20 (the user closed round 8). No lane running. Before the first lane: the governance tasks
of `IDEAS.md` Sec. 2 ("Still to do"). Ideas and the ledger of unexplained regularities: `rounds/R9/IDEAS.md`. Carried over from round 8: M52, stopped,
waiting for the cluster (item A1). Round 8's refereed record: `rounds/R8/RESULTS.md` (review `RESULTS_REVIEW.md`).

## Open items from round 8 (the user decides which become lanes)

Evidence and details: `rounds/R8/RESULTS.md` Sec. 3 (what a nonexistence proof in the elliptic-axis case still needs)
and Sec. 6, `rounds/R8/RESULTS_REVIEW.md` (Open ends), `rounds/R8/LANES.md` (Promising directions). Running cluster
jobs: `rounds/R9/JOBS.md`.

### A. Finishing round 8's work (cluster jobs and referees; no new lane)

1. (AX)(ii-a) first target mod p on the plane: request M52/IIA10, plane chart AN at 65521 and 65519 (state in
   `JOBS.md`); chart B is `[1]` on the plane at both primes. If AN is `[1]` at both: a fresh agent finishes M52 per its
   `NOTES.md`, then ONE joint referee of the first-target coverage: M52 + M41 CEN3 on h0 = 0 (with the root check of
   its stage-9 eliminant at a census prime with hits, `swarm/M41/REVIEW.md`) + AXP2b on 8h0 + g0 = 0 (round 7; outputs
   not in git: regenerate at 32009, add an independent leg). Then the first target holds mod 65521 for all g0 != 0,
   with a second prime piecewise. If AN gives no answer: the plane chart AN needs a reformulation (kind of B1).
2. (AX0)(i) mod p: request M48/C10SYM, chart AN at 65521 (state in `JOBS.md`); if `[1]`, chart AN at 65519, then the
   cluster-result check, an addendum to `swarm/M48/REVIEW.md` and the graph changes.
3. Referee readings still missing (job logs only): M47 G4 / G4G (interpolated export; three untested quadratic guards
   of chart nr3); M48 chart B at 65519 (compare the regenerated input with the logged sha256 5250f2ec).
4. Optional: CEN3 and AXP2b at 65519 (one-parameter cluster jobs), for one common second prime.

### B. Research (candidate lanes)

1. (AX)(i) for all (h0, g0, s0): the bottleneck of Theorem 1. Lines are decided mod p in seconds (weighted F4, K70);
   no plane is decided, even mod p (direct F4: K63, M51, M60; round 7's unsplit symbolic cluster runs: no answer in
   22-24 h). Needed: a reformulation that decides a plane (success test: one plane locally). Leads from the referees
   and the panel: a generic-fibre certificate plus finitely many special lines (the in-plane generic line is `[1]` in
   9 s); a K65 certificate on a weighted line (measure its size); a stage-9 criterion with an explicit, small failure
   set (M51's referee; M40's (R_A) failed this once, mod 53); differentiating along the symmetry line before
   expanding stage 10 (panel, Astra 4). Not yet tried: CORE10's
   split charts on the cluster (K18 says structure first; M52's split core closed a plane at 84 GB). h0 = 0 separately
   (census only). Model: Fable or Astra after the usage reset (22 Nov 04:00 New York time).
2. (ii-a) first target exact over Q, once A1 is `[1]`: K67 (bivariate certificates + Lemma C) on M52's charts B and
   AN (measure D first); K65 (line certificates) on h0 = 0 and 8h0 + g0 = 0.
3. (AX0)(i) exact over Q: three parameters, the same difficulty as B1.
4. (AX_p) with all four parameters: chart nr3 of (ii-b) and chart B of (ii-a) gave no answer with h^ symbolic (the
   h^ direction is the wall, K61); then the first target and (i). (AX_p) contains (AX), so (i) waits for B1.
5. Trust base of the exact results: an exact identity of CORE10 with M50's independently exported core (OCERT's
   verifier on e50's core; removes the one CLAIM link of generic validity of (AX)(i)); a full read of M25's line
   system (Lemma 1, Props. 2, 4, 5) and of qexp's Fact E (both accepted in outline).

### C. Housekeeping (small)

- Restate (AX0) and Theorem A0 at stage 10 in `swarm/M34/theorem.md` (stage 9 is false, M48).
- rank C = 26 at M56's zeros (computed, not certified); an E_T point at a second prime (M40); commit M57's D_k;
  fix M59's `rerun.sh`.
- Candidate knowledge entry after M52's referee: the split core closed (ii-a)'s plane chart B (84 GB, 5-8 h, two
  primes) where X37's unsplit stage-11 chart gave no answer (AX11R: 130 GB, 23 h).

### D. Open questions unchanged (Q3-Q9; facts with status open in the knowledge graph)

W-zeros of order >= 6 or with h(x0) = 0, W = 0 on the line near x0; (AX0_M) for M = 3..5; pressure at W = 0
crossings and C(p_axis) = 0; the general case far from symmetry (Q5: no real stage-10 jet with strain found, isolated
zeros not excluded); exceptional symmetric data; finite trigonometric degree >= 3; closed non-planar axes at third
order; cases outside every theorem (degenerate axis with u.B = 0, non-analytic fields, shells without axis, class (c)
away from the certified seeds).

Parked: quantitative rigidity from certificates (`IDEAS.md` 1); (AX0_M), M = 3-5 (M58 `PRIOR_ART.md`: low value).

## Lanes

Next free IDs: M61 (Claude), X38 (Codex).

| ID | Question | Model, cores | Started | State |
|---|---|---|---|---|
| M52 | (round 8) (ii-a) first target for all (h0, g0 != 0) at stage 10 mod p, split symbolic core (`swarm/M52/MISSION.md`; row in `rounds/R8/LANES.md`) | Opus max, cores 12-15 | 19 Nov 08:34 | ended 20 Nov: plane chart B and line h0 = 1 at two primes; plane chart AN no answer (`result.md`); joint referee (with CEN3, AXP2b) running |
