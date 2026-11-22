Last updated 2026-11-22 09:49 by the orchestrator (Claude Opus 5.5)

# Round 9: lanes

CLOSED 22 Nov 09:49 by the user; frozen. Open items and the carried-over lane M61: `rounds/R10/LANES.md`; the
round's refereed record: `RESULTS.md` (review `RESULTS_REVIEW.md`; snapshot `STATUS.md`).

Status: opened 20 Nov. Lanes agreed with the user on 21 Nov: M61 (B2, chart AN of (ii-a)): running; X38 (B1,
Astra): cluster campaign; M63 (U1, Fable) and M62 (B5): ended and refereed;
X39 (I1 + I15, Astra) and M64 (U3 + U2, Fable): ended
and refereed (the user: explore the ideas rather than further
mod-p / plane computations). Cluster jobs: `JOBS.md`. Process: `rules/` (decisions summarised in `IDEAS.md` Sec. 2). Explanation lanes for later:
`rounds/R10/IDEAS.md`.

## Open items from round 8 (the user decides which become lanes)

Evidence and details: `rounds/R8/RESULTS.md` Sec. 3 (what a nonexistence proof in the elliptic-axis case still needs)
and Sec. 6, `rounds/R8/RESULTS_REVIEW.md` (Open ends), `rounds/R8/LANES.md` (Promising directions). Running cluster
jobs: `rounds/R9/JOBS.md`.

### A. Finishing round 8's work (cluster jobs and referees; no new lane)

1. (AX)(ii-a) first target: decided mod 65521 and 65519 everywhere except chart L != 0 (AN) away from h0 = 1
   (`swarm/M52/REVIEW.md` and its Addendum 2026-11-21: CEN3's eliminant complete at 229 and 251, h0 = 0 also at
   65519). Chart AN: lane M61.
2. (AX0)(i) mod p: chart Q = 0 at two primes (checked 20 Nov); chart AN gave no answer at 65521 and needs a
   reformulation (`swarm/M48/REVIEW.md`, Addendum 2026-11-20); M61's weighted order may carry over.
3. M47 G4 / G4G: checked 21 Nov (`swarm/M47/REVIEW.md`, Addendum 2026-11-21): CLAIM at two primes; chart nr3 and
   chart B for all four parameters and s1 on 16h^ + g0 = 0 stay open.

### B. Research (candidate lanes)

1. (AX)(i) for all (h0, g0, s0): the bottleneck of Theorem 1. Lines are decided mod p in seconds (weighted F4, K70); no
   plane is decided, even mod p (direct F4: K63, M51, M60; round 7's unsplit symbolic cluster runs: no answer in 22-24
   h). Needed: a reformulation that decides a plane (success test: one plane locally). Leads from the referees and the
   panel: a generic-fibre certificate plus finitely many special lines (the in-plane generic line is `[1]` in 9 s); a
   K65 certificate on a weighted line (measure its size); a stage-9 criterion with an explicit, small failure set (M51's
   referee; M40's (R_A) failed this once, mod 53); differentiating along the symmetry line before expanding stage 10
   (panel, Astra 4). CORE10's split charts were never run on the cluster; but the split cores of (ii-a) (M52) and
   (AX0)(i) (M48) closed their special charts there and not their generic ones (K18): a plane of (i) needs a
   reformulation of the generic chart, not a bigger run. h0 = 0 separately (census only). Model: Fable or Astra after
   the usage reset (22 Nov 04:00 New York time).
2. (ii-a) first target: mod p the generic chart AN (L != 0) is open away from h0 = 1 (ideas I11-I13); over Q, the
   decided pieces can be lifted now: K67 (bivariate certificates + Lemma C) on chart B of the plane (measure D first),
   K65 (line certificates) on h0 = 0, 8h0 + g0 = 0 and h0 = 1.
3. (AX0)(i): mod p the generic chart AN is open (no answer at 65521, `swarm/M48/REVIEW.md` addendum); over Q three
   parameters, the same difficulty as B1.
4. (AX_p) with all four parameters: chart nr3 of (ii-b) and chart B of (ii-a) gave no answer with h^ symbolic (the
   h^ direction is the wall, K61); then the first target and (i). (AX_p) contains (AX), so (i) waits for B1.
5. Trust base of the exact results: an exact identity of CORE10 with M50's independently exported core (OCERT's
   verifier on e50's core; removes the one CLAIM link of generic validity of (AX)(i)); a full read of M25's line
   system (Lemma 1, Props. 2, 4, 5) and of qexp's Fact E (both accepted in outline).

### C. Housekeeping (small)

- Restate (AX0) and Theorem A0 at stage 10 in `swarm/M34/theorem.md` (stage 9 is false, M48).
- rank C = 26 at M56's zeros (computed, not certified); an E_T point at a second prime (M40). (M57's D_k and M59's
  `rerun.sh`: done; the large certificates can be regenerated from git and checked against the recorded hashes.)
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

Next free IDs: M68 (Claude), X41 (Codex).

| ID | Question | Model, cores | Started | State |
|---|---|---|---|---|
| M52 | (round 8) (ii-a) first target for all (h0, g0 != 0) at stage 10 mod p, split symbolic core (`swarm/M52/MISSION.md`; row in `rounds/R8/LANES.md`) | Opus max, cores 12-15 | 19 Nov 08:34 | ended 20 Nov; refereed jointly with CEN3, AXP2b (`REVIEW.md`): charts ACCEPTED as constructions, plane chart B and line h0 = 1 CLAIM at two primes; chart AN open |
| M62 | B5: CORE10 equals M50's core exactly (harmonised pivots, two checkers); then qexp's other exports (`swarm/M62/MISSION.md`) | Opus max, cores 4-7 | 21 Nov 09:04 | ended 09:38; refereed (`REVIEW.md`): all ACCEPTED (exact); CORE10, e50, qexp's exports exact; pivot lemma |
| M63 | U1: why stage 10 is five functions on the stage-9 variety (coker of the 12 x 12 invariant system), and what it says about (i), (ii-a); exploration (`swarm/M63/MISSION.md`) | Fable max, cores 12-15 | 21 Nov 09:04 | ended 10:30; refereed (`REVIEW.md`): structure, re-centring equivalence and the five functionals ACCEPTED (exact, all h g s != 0); identifications CLAIM; no route to (i) |
| X38 | B1: (AX)(i) at all parameters: one plane mod p by certificates over its function field, or a reduction (`swarm/X38/MISSION.md`) | Astra ultra, cores 8-11 | 21 Nov 09:04 | ended 19:13; refereed with the campaign's cluster check (`REVIEW.md`): plane h0 = 3 at stage 11 CLAIM (two 31-bit primes, one exporter chain); plane-certificate and fibre lemmas ACCEPTED |
| M61 | B2: (ii-a) first target, chart AN on the whole (h0, g0)-plane mod p by weighted F4 (I12); g0 = 6 at two primes; one cluster request (`swarm/M61/MISSION.md`) | Opus max, cores 0-3 | 21 Nov 09:26 | paused 14:55 until M61/IIA10W answers (local work done: g0 = 6 at two primes, generic lines [1]; NOTES.md RESUME HERE) |
| X39 | I1 + I15: the obstruction tower at the crossing (derivatives along axis / symmetry line; generated by six functionals?); what (AX)(i) becomes; exploration (`swarm/X39/MISSION.md`) | Astra ultra, cores 4-7 | 21 Nov 14:08 | ended 15:10; refereed (`REVIEW.md`): canonical image every L >= 9, line/axis transfer, finite generation off h = s and its failure on h = s ACCEPTED; moving connection in outline |
| M64 | U3 + U2: where the monomial pivots come from (per-stage triangular blocks; predicted special lines incl. 24h0 + g0), and why stage 10 decides (count model); exploration (`swarm/M64/MISSION.md`) | Fable max, cores 12-15 | 21 Nov 14:08 | ended 15:35; refereed (`REVIEW.md`): gauge and syzygy, dictionary (stages 5-11), CORE10's pivots, U6, N17 = Omega_0 ACCEPTED; count model for U2 heuristic |
| M65 | (AX)(i) over the reals: the elliptic scope g(g - 4h + 4s) > 0 (check first), a mechanism where reality enters, (R_A) over R; exploration (`swarm/M65/MISSION.md`) | Fable max, cores 12-15 | 21 Nov 20:12 | ended 00:45; refereed (`REVIEW.md`): scope D_ell ACCEPTED (Theorem 1 needs (i) only on g(g-4h+4s) > 0); certified real triple zeros; E_T(R) non-empty, (R) refuted; stage 10 excludes that jet |
| X40 | I20: the stage-9 / stage-10 obstruction off the crossing (Fuchsian degeneration in a0), U11, U10, U9; the analytic version of (AX)(i); exploration (`swarm/X40/MISSION.md`) | Astra ultra, cores 4-7 | 21 Nov 20:12 | ended 20:40; refereed (`REVIEW.md`): closure lemma, scope table ACCEPTED; U11 on an actual arc CLAIM; Theorem 1 at any finite stage / analytic version recorded (c288533e) |
| M66 | I16: the stage-10 obstruction at general (non-symmetric) axis-type jets (count 14; general re-centring identity; odd-sector rigidity near the invariant family; Y'); what (AXG_10) / (A*_10) reduce to besides (AX)(i); exploration (`swarm/M66/MISSION.md`) | Fable max, cores 8-11 | 22 Nov 00:46 | ended 02:13; refereed (`REVIEW.md`): general re-centring identity, nine directions with complex pivots, 14 functionals, Y' 6-jets do not extend ACCEPTED; pitchfork numerical; Theorem G needs no (AX)(i) |
