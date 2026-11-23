Last updated 2026-11-23 18:07 by the prior-art checker of M82 (Claude Opus 5.5)

# M82: the (ii-a) first target exact over Q by K67 at stage 11; phase 1, shrink and price

**Status of this brief.** Written for the case the prior-art check names (`PRIOR_ART.md`, Recommendation): launch
only if M83's check finds Route IIa-2 blocked (a stratum no finite check closes) and the user wants exactness at a
cluster price of about 3e4 core-h (range 1e4-1e5) and about 1 TB of certificate data; or if a cheaper presentation
(degree at most about 1200) turns up. This lane does phase 1 only: it shrinks and prices the certificates and writes
the cluster plan. It builds no plane certificate; phase 2 (the campaign) needs the user's go.

Kind: pipeline lane. Model: Opus, maximum effort. Cores 4-7 locally. Cluster requests allowed (calibrations below;
not the campaign). Budget 150 min, with a checkpoint at 75 min.

## The question

Can the first target of (AX)(ii-a), at stage 11, be made exact over Q for all (h0, g0) with g0 != 0, by K67's
two-parameter certificates (three bivariate certificates of chart N, exact local intersection bounds, one resultant
gcd mod p; M57's pipeline for the second target)? Phase 1: what is the smallest certificate (degree, unknowns, bits),
what does the whole proof cost, and what besides the plane certificates does it need?

Statement proved if phase 2 succeeds: no stage-11 jet with s0 = 0 and nr2 != 0, for every (h0, g0) with g0 != 0. That
is the (ii-a) part of fact 71997388 ("(AX) at finite stages"), which is the hypothesis Theorem 1 uses; it is weaker
than fact f55883cb (stage 10), which stays open.

## What is known (pointers)

- The gate (`PRIOR_ART.md`, `prior/measurements.txt`): chart N's certificate degree on l1 = (1234 + 567t,
  891 + 2345t), mod 2^31 - 1: stage 10 at best 2638; stage 11 1493-2075 over 19 weightings of the lift (best
  wp(3,7,6,1,1,3,12): 1493; wp(3,6,6,1,1,3,12): 1517 with n = 1225, 777 non-zero unknowns, 8.4-8.9 kbit at small
  points); stage 12 not lower (1490 for wp(3,6,6,1,1,3,12), with n = 1474). l2 gives the same degrees as l1.
- The price table and the pieces outside chart N: `PRIOR_ART.md`, "Reading".
- Stage-11 and stage-12 cores already built (git-ignored, regenerable): `swarm/M82/scratch/` (sha256 in
  `prior/README.txt`). Do not rebuild them under `swarm/sw run`: its `ulimit -v` kills the FLINT core builds at a
  fraction of their resident memory (PRIOR_ART "What is new"); if a rebuild is needed, ask the orchestrator to run
  `prior/run_cg.sh` (cgroup cap on resident memory).
- K67's method: refereed and exact (M57, M59); X38's mod-p plane route (~100 core-h) for orientation only.
- Mod p: the first target is decided on the plane at 65521 (M61, unrefereed); 65519 is running again (30237132).

## What is wanted (phase 1, in this order)

1. **Shrink** (first hour). Minimal total degree d of chart N's stage-11 certificate: a systematic search over lift
   weightings (weights of a2v, a3v, a7v, s1v, nr2, nr3; zt heavy, so that the inverse row stays unused) and the
   degree-ascending column orders, on l1, confirmed on l2. One measurement is about 2-3 min on one core
   (`prior/README.txt` has the commands). Report the three best orders of one support and their shared factors on
   both lines (`prior/gcd3_82.py`): K67 needs three orders with no common curve off the boundary. Stop the search when
   20 further weightings give no gain. Row subsets: only if they keep the system `[1]` at points and the degree drops.
2. **Price exactly.** (a) One vertical line h0 = c sampled at one prime by M57's `biv_cert.py` engine adapted to chart
   N (series in g0; the time per line and its g0-degree); (b) one cluster request: an exact K65 line certificate on l1
   with the best order (about 1e6 coefficients, a few hundred primes, an estimated 10-20 core-h), for the true
   coefficient bits and number of primes; (c) the cost table of the campaign (sampling core-h, storage, reconstruction
   memory per unknown, exact checks, Lemma C resultants), with the assumptions named.
3. **The pieces outside chart N.** (a) The guard lines h0 = 0 and 8h0 + g0 = 0 at stage 11: a one-parameter core with
   the line substituted before the elimination (K59), its K65 size; (b) the lines through the origin shared by the
   chosen orders (on l1: g0 = 2h0, 4h0, 8h0 for one family): are the rows `[1]` at points of each (M72's test), and
   the K65 size on each; (c) the boundary points for Lemma C (origin, infinity): the multiplicities to be bounded.
4. **Cluster plan for phase 2**, as `cluster/README.md` sections the orchestrator can submit after the user's go:
   restart-safe sampling tasks (one vertical line and one prime per task), streaming reconstruction per unknown
   (K65's `recon_fast.py` pattern), the exact checker (K65's streaming evaluation checker), Lemma C. Do not submit the
   campaign.

## What we learn

- If d falls to about 1200 or below, or the exact price is under about 1.5e4 core-h: phase 2 becomes a planned
  cluster campaign, and (ii-a) can become exact over Q (with (i) still open, Theorem 1 stays conditional on (i)).
- If d stays near 1500 and the exact price is above about 3e4 core-h: exactness of (ii-a) by certificates is priced
  and parked; Route IIa-2 (M83) is the route to a proof, and the mod-p UNIT at two primes stays the evidence.
- Either way: the guard-line formulations at stage 11 and the shared-line structure, which any exact route needs.

## Required reading

- `swarm/M82/PRIOR_ART.md`, `prior/README.txt`; `swarm/M72/PRIOR_ART.md` (the stage-10 measurement and its method).
- K65, K67, K59, K64, K19, K70, K18 in full (`knowledge/methods.md`); K31 (workstation pitfalls).
- `knowledge/attempts.md`, "(AX)(ii-a) first target".
- Facts f55883cb, 71997388, 80ed3538, dc3f3ff7 (`swarm/sw facts show <id>`).
- `swarm/M57/theorem.md`, `REVIEW.md`, `rerun.sh`, `biv_cert.py`, `recon_biv.py`, `verify_flint.py`,
  `exact_geom.py`; `swarm/M59/theorem.md` (stripping a shared curve); `swarm/M55/recon_fast.py` and
  `swarm/M55/referee/ref_evalcert.py` (reconstruction and checking at scale); `swarm/X38/REVIEW.md` verdicts 1-3
  (line certificates at stage 11; the Pade projection pitfall).
- `swarm/M52/result.md` Secs. 1-2 (chart N's construction and its soundness: dropped rows, eliminated unknowns, ratio
  form); `rounds/R10/STRATEGY_i.md` Secs. 6-8.

## Standards and limits

- Every degree is mod one prime and on lines: a size, never evidence for the graph. Pade with independent random
  projections (`prior/padedeg82.py`), never a constant projection (X38's pitfall).
- One heavy process at a time on cores 4-7 (two light ones at most); 3 GB each, 6 GB for one run.
- A run stopped by a local limit is unfinished, not a result.
- No plane certificate, no campaign submission. Cluster requests: the calibrations of item 2 (b) and, if needed, a
  core rebuild.
- Stop when items 1-4 are done, or at the budget: then `result.md` with the measured price, the plan, and the
  recommendation for phase 2.
