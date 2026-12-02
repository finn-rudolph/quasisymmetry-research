# M131: the universal degree of (AX)(i) at stage 11 (a measurement)

Brief by the orchestrator. The user chose this lane from the R14 strategy panel on 2 Dec. The idea is the panelist
Opus's (`rounds/R14/strategy/opus.md`, Sec. 1 and P1); read those sections first. This is the one jet-route lane of
the round, and it is a measurement, not a campaign.

## The question

Is there an exact universal identity, g0^a s0^b h0^c · 1 in the stage-11 ideal of (AX)(i), valid for all parameters
at once? What would it cost?

Background:
- (AX)(i) is decided mod p at stage 11 on h0 g0 s0 != 0 [0ff527cf] and on the plane h0 = 0 [d8c90967], at two primes
  (CLAIM).
- What is missing is characteristic 0: M93's lift is unfinished (the "missing" list of [0ff527cf]).
- CERT21D, running, is the exact certificate for the (ii-a) first target. An exact universal identity for (i) would
  remove the remaining CLAIM inputs of Theorem 1 [c288533e].
- A referee checked Opus's combination (`swarm/ORCH/review_R14_composed_claim.md`). It holds at CLAIM grade: (i) at
  stage 11 rests on two primes; the (ii-a) input at stage 17 rests on one prime. What exactness still needs for (i) is
  the lift of the stage-11 units, or exact certificates covering the real points of pi(E_T(R)) ∩ Z(R) ∩ D_ell. A
  universal identity is one way to supply that.

## Steps

1. **Template.** Use M120's graded probe (LUPROBE, `swarm/M120/`; CERT21D found kappa^2 g^17 r2 at universal degree
   21), applied to M60's three-parameter core as M88's W11ALL ran it: qexp and core60, weights (3,2,4,3,5)
   (`swarm/M88/result.md`, `swarm/M88/cluster/README.md`).
2. **Smallest universal pure degree, mod p.** Find the smallest D with a guard monomial times 1 in the degree-D
   piece:
   - first on the plane h0 = 0 (d8c90967's core: 70 rows, 14 unknowns, small);
   - then on one line through the origin;
   - then the gap between the line degree and the universal degree. M120 found a gap of 3, and M127's referee saw
     it in every weighting tested.

   Choose the grading carefully. M127 found that the Euclidean (kappa) and parabolic gradings differ
   (`swarm/M127/REVIEW.md`), and its referee notes that dropping the columns no row meets saves a lot in parabolic
   weightings.
3. **Cost.** Estimate the size of an exact Dixon certificate at that D for the whole domain: memory, time, the
   LU-block size compared with CERT21D's 578 GB.
4. **Job spec.** Write the job specification as a section of `swarm/M131/cluster/README.md`. **Do not register it
   with `swarm/sw ask`:** the user decides whether it runs.

## The critic's test (`rounds/R14/critic.md`)

State it in `result.md`. If the certificate exists and runs, a counterexample to Theorem 1's conclusion can live only
outside its hypotheses (no stellarator symmetry, pressure, a degenerate axis, all lines closed, a singular witness),
not in an exceptional set of data. Say whether the measured degree makes that reachable.

## Known results (do not re-derive)

- [0ff527cf], [d8c90967] and [c288533e] (`swarm/sw facts show <id>`; index: `swarm/sw facts render --index`; do not
  read `knowledge/graph/` in bulk).
- M88 and its review (W11ALL: 161 GiB mod p, 14-28 h).
- M120 (LUPROBE, CERT21D's design).
- M127 and its review (gradings, the beta family, the zero-column saving).

## Setup

- Model: Opus, effort xhigh.
- Cores 12-19: run with `SW_CORES=12-19 swarm/sw run M131 ...`, and `SW_MEM_GB=3`.
- Memory: 3 GB in total. The workstation has 15 GB for four lanes. If a measurement needs more, say so in the job
  spec rather than forcing it.
- Time limit: 4 hours from the start.
- No cluster submission.
- Rules: `rules/LANE.md`.
- Do not touch CERT21D, its worktree or M120's files; copy what you need.
- `result.md`: the measured degrees with primes and controls, the gap, the cost estimate, the go/no-go, and the
  critic's test.
