Last updated 2026-11-28 23:43 by M120's brief writer (Claude Opus 5.5)

# M120: the (ii-a) first target at finite stages, at every real (h0, g0)

## The problem

`statements/AX.md`, part (ii-a), first target: for every real (h0, g0) with g0 != 0 there is a stage L >= 6 such that
every chi in J_L(h0, g0, 0) has nr2 = 0. The stage may depend on the point. Prove it exactly (exact arithmetic over Q,
or over a number field at an algebraic point), with every region of every certificate explicit.

- Theorem 1 uses it only on D_ell,0 = {g0 (g0 - 4h0) > 0} ([6394de0d]; in the chart below: gamma > 0 or gamma < -2,
  and all of h0 = 0). With it there, Theorem 1's container form [30948700] has no open finite input. Real
  (h0, g0) suffice; complex certificates are welcome but not needed.
- ni2 = 0 then follows from the second target, which is proved at stage 10 [dc3f3ff7]. M112's certificates give both.
- The reflection (h0, g0) -> (-h0, -g0) maps J_L to J_L (`swarm/M112/astra/PROOF.md` Sec. 4).

## What is known

1. **Stage 15, generic (M112, the user's astra-AX experiment; exact, ACCEPTED, relative to its exporter).**
   - Equations: `swarm/M112/astra/PROOF.md`.
     - Sec. 1: a jet recursion in line data r_k, i_k, b_k and plane data t_{k,l}, with b = -h0, g = g0/2.
     - Sec. 2: 29 selected coefficients of the stage-15 conditions, of weight <= 2M - 3 under (x, y, z) -> (2, 1, 2),
       M = 6.
     - Sec. 4-5: the certificates.
   - The chart: rho = h0^2, gamma = -g0/(2h0). The odd unknowns are multiplied by b, and linear eliminations divide only
     by monomials in rho gamma. This leaves 17 polynomials in r2, r3, t2,1, b2..b5 over Q[rho, gamma]: degree 5-9 in
     the unknowns, up to 21 in (rho, gamma).
   - The certificate: a Macaulay matrix (4812 x 4430, multipliers from one `lift` mod p at (1, 1)) has rank 3849 over
     Q(rho, gamma). The rank of its restriction to the kernel support is <= 813 identically. Hence r2 and t2,1 lie in
     the ideal wherever rho gamma != 0 and the rank does not drop.
   - Z' (the rank-drop set, together with rho gamma = 0) is not explicit. Points of the complement: (-1, 2), (1, -2)
     and the list in `swarm/M112/review/membership_ii-a.txt`. One rank mod p tests a rational point
     (`membership.py`).
   - Accepted: the derivation and the selection were re-derived, and the recursion was checked through stage 8 by an
     independent forward engine. The rank bound was computed by two engines. The 29 equations have one exporter, the
     experiment's `verify.py` (Singular). Read: `swarm/M112/REVIEW.md`, verdicts 1-2 and 4 and the addendum of 28 Nov
     ("Reading", "Independence").
   - Code: `swarm/M112/astra/` (`verify.py`, `generic.py`, `parameter_rank.c`, `rank_check.c`; sha256 in
     `SHA256SUMS.txt`). Driver without the rank runs: `swarm/M112/review/pipeline.py`.
2. **Nothing exact at h0 = 0** at any stage ([dc3541db]: stage 10, mod three primes). The experiment's elimination
   order has no constant pivots at b = 0 (t3,1, r4, ... drop out).
3. **No counterexample is expected.** At stage 10 the first target holds mod p at every F_p-point at 25 primes, and on
   each piece of the plane at two primes [f55883cb] (CLAIM).
4. **The brief writer's first test** (`swarm/M120/brief/`; msolve mod 65521 and 65519, so CLAIM).
   It treats parameters as unknowns, with guards for the divisions and Rabinowitsch targets r2 and t2,1:
   - **Lines gamma = c, rho unknown (the 17 polynomials):** `[1]` for all ten values tried, in 3-5 s and 0.3 GB.
     The values: 5/7, 4, 8, -2, -1/2, -3/2, 1, -1, 2, -4. They include the special lines 8h0 + g0 = 0,
     16h0 + g0 = 0 and g0 = 4h0.
   - **Line rho = 1, gamma unknown:** `[1]` in 60 s and 1.9 GB.
   - **The plane h0 = 0:** `[1]` in 3-4 s for every g0 != 0. The chart is sigma = g^2: the odd unknowns (b_k, i_k,
     t_{k,l}) are multiplied by g, the lowest power of g is divided out, and i2..i6 are eliminated linearly. 24
     polynomials in 13 unknowns and sigma remain.
   - **Not results** (killed by a 3 GB cap): both parameters unknown, in the chart (rho, gamma) and in the chart
     (sigma, beta = b/g), which also covers h0 = 0; and h0 = 0 unscaled.
   - So the set where the subsystem itself fails is probably empty. Z' is then an artifact of one multiplier set.
5. **The round's strategy agent: tests on M112's matrices** (`rounds/R13/STRATEGY.md` Sec. 0 and 5; logs and
   `pivot_degrees.c`, `pivot_full.c` in `rounds/R13/strategy/`).
   - **T4:** the fraction-free elimination of A_O over Z[rho, gamma] (the upper-bound side) records 813 pivots of total
     degree <= 34, most <= 16, in 13 s. Where no recorded pivot or content vanishes, a recorded elimination of the
     full A gives the lower bound too. So its factors would be an explicit curve list containing Z'.
   - **T5:** the full A has rank 3849 at the test point. Its elimination over Z in a dense layout ran out of 3.5 GB
     after 7 min: unfinished.
   - **T3:** Singular std over F_32003(rho, gamma) gave no answer in 18 min.
6. **Tools.**
   - M119, `swarm/M119/lane/ZERO_H_SAMPLE.md`, the one-parameter template:
     - a coordinate kept as a coefficient;
     - a rank bound over Q(q);
     - two minors, by a degree bound and exact interpolation;
     - their gcd, and each exceptional fibre decided by itself.
   - M119, `AX_GENERIC_DUALS.md`: an upper rank bound from functionals at infinity.
   - M57's closure of a two-parameter statement over Q (`swarm/M57/theorem.md`, Sec. 3, Lemma C): a few certificates
     with explicit denominators of degree 161-223, which have no common zero.

## What is wanted

- **(a) h0 = 0, exactly, for every g0 != 0.**
- **(b) h0 != 0, exactly, at every real (h0, g0) with g0 != 0** (at least on D_ell,0). Each certificate's
  exceptional set must be explicit and decided. One way: a single identity (rho gamma)^a r2^m in the ideal, with no
  exceptional set. Another: certificates whose denominators have no common real zero in the region, with the leftover
  points decided one by one, at stage 15 or a higher stage.
- **(c) A second exporter of the stage-15 equations,** independent of `verify.py` from the equations on.
  - It is written from the statement's definitions. Candidates: T and D computed directly, as
    `swarm/M119/review/direct_engine.py` does through stage 10; or qexp [8da8c3b8] through the line-data dictionary.
    `swarm/M112/review/forward.py` has a dictionary through stage 8.
  - It shows that the polynomials the certificates use follow from its stage-15 conditions, or it decides the
    decisive points or lines itself.
  - Skip (c) if `INBOX.md` says an independent lane does it.

If (a) and (b) succeed, (AX) at finite stages [71997388] has only (i) left, and Theorem 1's container form holds with no
open input: a field's crossing data with s0 = 0 are excluded. If they fail, the result is the explicit set of
(h0, g0) where no certificate was found, with the reason. Today the s0 = 0 container is pi(E_A(R)) cap D_ell,0
[4fdfb117], and nobody can list it.

## Angle

M112's rank certificates over the parameter field. M119's dual-functional rank bound and its h0 = 0 route are tools.
The exceptional set to make explicit is that of the certificates you build. Do not attack M112's Z' through its
minors, which have degree in the thousands. Better candidates:
- a recorded elimination whose pivots have low degree (item 5);
- one parameter at a time, which is cheap mod p (item 4).

The first test suggests that the subsystem has no true exceptional set.

## Setup

- Lane in the repository (`rules/LANE.md`). Model Fable, effort xhigh. Cores 0-7, about 6 GB (`SW_MEM_GB=6`).
- The memory limit of `swarm.slice` (9 GB) is shared with other agents' runs: check `free -g` before a run above
  2 GB.
- Time limit 10 h. The cluster by request.
- Started 2026-11-29 07:20 (the orchestrator); the time limit ends at 17:20. No other lane is running.
- Extended 2026-11-29 15:10 (the user): the time limit now ends at 21:00, because the workstation is suspended for about
  4 h from now.

## Reading

- `statements/AX.md`;
- `swarm/M112/astra/PROOF.md` and the code it names;
- `swarm/M112/REVIEW.md`, verdicts 1-2 and 4 and the addendum of 28 Nov;
- `swarm/M119/lane/ZERO_H_SAMPLE.md`;
- `swarm/M120/brief/` (scripts; logs `out_t1_*.txt`);
- facts [f55883cb], [dc3541db], [30948700], [6394de0d] (`swarm/sw facts show <id>`).
