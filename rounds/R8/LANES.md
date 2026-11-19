Last updated 2026-11-19 02:49 by the orchestrator (Claude Opus 5.5)

# Round 8: lanes

Status: started 18 Nov 14:31 with M39 (the user's choice). Running: M41, M44, M46; M47 ((AX_p)) after its prior-art check. X37 refereed. Round 7's lanes have all ended (M35 last, 18 Nov
~08:40; refereed: `swarm/M35/REVIEW.md`).

## Candidates under discussion

- (AX0)(i), the simple zero with s != 0: a lighter formulation than (h, s) symbolic (`STATUS.md`).
- (AX_p) with symbolic parameters: M35's requests S2, S3 (`swarm/M35/cluster/README.md`).

## Lanes

| ID | Question | Model, cores | Started | State |
|---|---|---|---|---|
| M39 | the shared library `qslib` (`swarm/M39/MISSION.md`; prior-art check `PRIOR_ART.md`: launch with changes, applied) | Fable max, cores 0-3 | 18 Nov 14:31 | ended ~16:15: all six items (`result.md`); refereed: all modules ACCEPTED (`REVIEW.md`); moved to `qslib/` 18 Nov |
| X37 | formulation benchmarks for (AX)(ii-a), (i) with stop rules (`swarm/X37/MISSION.md`, revised after `PRIOR_ART.md`) | GPT-6.2 Astra max (Codex), cores 12-15 | 18 Nov 21:26 | ended 23:26 (one 2 h Codex turn): chart r2 = 0 of (ii-a) decided at stage 10 for all (h0, g0 != 0) mod two primes, exact on h0 = 0; chart r2 != 0 at stage 11 sent to the cluster (AX11R) (`result.md`); refereed: chart r2 = 0 CLAIM two primes cross-checked, h0 = 0 certificate ACCEPTED, diagonal stage 9 ACCEPTED (conditional) (`REVIEW.md`) |
| M42 | exact partial theorems: (A) generic validity of (AX)(i) over Q (upper bound on the stage-9 cover, exact slice), (ii-a) as phase 2; (B) tangent cone as a side item (`swarm/M42/MISSION.md`, revised after `PRIOR_ART.md`) | Opus max, cores 8-11 | 18 Nov 21:27 | ended ~22:52: (A) not proved, obstruction pinned to one orbit O* at infinity; reduction lemma; no BKK certificate in these coordinates (`result.md`); refereed: Lemma 1 ACCEPTED (conditional), core and B-faces exact, rest CLAIM (`REVIEW.md`) |
| M40 | the re-centring mechanism for (AX)(i) and (ii-a) (`swarm/M40/MISSION.md`, revised after `PRIOR_ART.md`); referee: Opus | Fable max, cores 0-3 | 18 Nov 21:36 | ended ~00:12 (context): mechanism = one-directional implication (R) => (i), nr2-half of (ii-a); (R) holds on 20 slices at two primes but fails at isolated points; chart B empty at stage 10 on 7 lines; real question open (`result.md`); refereed: Lemma 1, Theorems 2, 3 ACCEPTED, rest CLAIM; no follow-up lane recommended (`REVIEW.md`) |
| M41 | locate the exceptional set of (AX)(i), (ii-a): census over F_p with a positive control, cluster (`swarm/M41/MISSION.md`, revised after `PRIOR_ART.md`) | Opus max, cores 4-7 | 18 Nov 21:49 | running |
| M44 | an exact (W)-only equilibrium with nested tori; after `PRIOR_ART.md` narrowed to L2's branch with a 1-2 h decisive test (M7's periodic solver, planar stratum, M = 12, 16, against the S3 control) (`swarm/M44/MISSION.md`) | Fable max, cores 12-15 | 19 Nov 23:57 | ended ~02:24: no exact (W)-only example; S4 floor is an unconverged valley (numerical); at the straight-axis corner c_a -> 0 of L2's branch no first-order (W) bending survives order r^5 when B0 has a critical point on the axis (exact over Q given the normal form) (`result.md`); refereed: corner theorem ACCEPTED (computer-assisted), B0 non-constant; no torus at finite N covered; no follow-up lane (`REVIEW.md`) |
| M43 | generic validity of (AX)(i): exact slice at p0 first, stage 9 without infinity over p0, then O* by an expansion moving with O*(p) (`swarm/M43/MISSION.md`, revised after `PRIOR_ART.md`) | Opus max, cores 8-11 | 19 Nov 00:17 | ended ~01:28: exact certificate at p0 (no stage-10 solution, two checkers); Lemma 2 reduces to stage 9 (b9) + pivots (c, CORE10 pending); (b9) not proved, pieces at infinity listed; the h0 = s0 escape goes to z5, not O* (`result.md`); refereed: Prop 1 (exact slice) ACCEPTED, Lemma 2 ACCEPTED as a conditional, rest CLAIM / numerical (`REVIEW.md`) |
| M45 | B2 re-targeted by its prior-art check (circle action not new): M28's G7 one-torus test with a one-hour gate (linearised one-torus system at a Solov'ev torus, modes |k| = 2, 3) (`swarm/M45/MISSION.md`) | Fable max, cores 0-3 | 19 Nov 00:30 | ended ~01:55: generic tori rigid at first order (k = 2, 3 at Solov'ev c = 2); exceptional up-down-symmetric tori in codimension one with a non-Killing kernel that does not extend to the second neighbourhood (Conjecture R2) (`result.md`); refereed: Lemmas 1-4 ACCEPTED, rest numerical; the conclusion about stellarator-symmetric fields overstated; no follow-up lane (`REVIEW.md`) |
| M46 | generic validity of (AX)(i): the condition at infinity (b10) over p0, time-boxed with two gates (persistence of the B-face components; positive control at z5 must give h0 - s0); follows M43's referee and CORE10 (`swarm/M46/MISSION.md`, revised after `PRIOR_ART.md`); referee: Opus | Fable max, cores 8-11 | 19 Nov 02:23 | running |
| M47 | (AX_p): (ii-b) and the chart-B target of (ii-a) for all four parameters at stage 10; (i), chart A on lines and slices (contains vacuum (AX)) (`swarm/M47/MISSION.md`, re-scoped after `PRIOR_ART.md`); cluster test T1 first; referee: Opus | Opus max, cores 0-3 | 19 Nov 02:49 | running |
