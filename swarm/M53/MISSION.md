Last updated 2026-11-19 07:47 by the orchestrator (Claude Opus 5.5)

# M53: pilot for exactness over Q: X37's chart B of (AX)(ii-a) for all (h0, g0) (round 8)

You are lane M53 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. Read also `PRIOR_ART.md` in this directory,
`rounds/R8/STATUS.md` (row (AX)(ii-a)), `KNOWLEDGE.md` (K23, K40, K51, K53, K56, K57, K58), X37 (`swarm/X37/result.md`,
`REVIEW.md`: the chart split, the stage-10 result for chart B mod two primes, the exact certificate on h0 = 0), M49
(`swarm/M49/`: OCERT, modular interpolation in three parameters, CRT, rational reconstruction, exact verification of
polynomial identities with python-flint; `REVIEW.md`), M43 (`cert_slice.py`: restricted-support lift over Q at one
point), M44 (`corner/cert_minors.py`: certificates through minors), and the panel's approach 3 (Astra:
`rounds/R8/panel/answer_astra.md` Sec. 3: an exact identity D(h, g) = sum b_i F_i in the chart equations).

## Question

Most all-parameter results of (AX) are CLAIMs mod p. A proof needs them over Q. The cheapest test case: X37's chart B
of (ii-a) (s0 = 0, nr2 = 0 forces ni2 = 0) at stage 10, decided for all (h0, g0) with g0 != 0 mod two primes, exact
only on h0 = 0. Task: make it exact over Q(h0, g0), i.e. exhibit and verify exactly an identity
D(h0, g0) * (unit or guard power) = sum_i b_i F_i in the chart-B equations (D a nonzero polynomial in the parameters,
ideally a product of the guards), and treat the locus D = 0 separately; or measure precisely why it is out of reach.
The method is the deliverable as much as the result: it is the template for lifting the other mod-p results.

## What to do

1. Measure first: the size of a certificate (cofactors b_i, or a dual / minors certificate, whichever form is smallest)
   at one point mod p and on one line through it (degree in the line parameter by rational reconstruction); estimate the
   two-parameter size before building it.
2. If small enough: build it by modular interpolation over (h0, g0) (cluster array if needed, as OCERT), CRT and
   rational reconstruction, and verify the identity exactly with python-flint; a second, independently written verifier
   (K40); a negative control.
3. The exceptional locus D = 0 (and the guards): separately, exact where cheap.
4. Write the method so another lane can apply it to (ii-b)'s last line, (i) via M51's core, and (AX0)(i).

## Deliverable and stop

`swarm/M53/result.md` (and `theorem.md`): chart B of (ii-a) exact over Q for all (h0, g0) off an explicit locus, or the
measured size and the reason it does not fit; the method. Stop rules: if the line certificate's degree points to more
than about 10^6 coefficients for the two-parameter certificate, stop and report; one cluster request at most; stop when
your context is nearly used up.

## Practical

Model: Opus, effort max (Fable usage limit until 22 Nov). Cores 4-7; 3 GB per run; one heavy run at a time. msolve only
through `qslib.msolve` or `swarm/sw run`; Singular installed. Cluster requests: `rules/LANE.md` (`swarm/sw ask`).
