Last updated 2026-11-19 16:28 by the orchestrator (Claude Opus 5.5)

# M59: (AX0_2)(i) exact over Q for all (h, s) with h s != 0, by M57's two-parameter certificates (round 8)

You are lane M59 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`, `rules/CLUSTER.md`. Read also `PRIOR_ART.md` in
this directory (it corrected this brief and measured everything below; its scripts in
/tmp/claude-1000/-home-d92-Code-mhd/541ae3de-4ea1-49a1-82a5-fd0bbacd32c2/scratchpad/prior_M59/, e.g. `ax0_q59.py`,
`biv59.py`, `curvegcd59.py`, `bnd59.py`, `k64_59.py`, are your starting point: copy what you need), M57
(`swarm/M57/theorem.md`, `result.md`, `REVIEW.md`, `biv_cert.py`, `recon_biv.py`, the checkers, `rerun.sh`: the refereed
method and Lemma C), M53 (`swarm/M53/theorem.md` Theorem 2, the export path, `cert_line.py`), M34 (`swarm/M34/`:
(AX0_2), Theorem A0), `rounds/R8/STATUS.md` rows (AX0_2), Theorem A0, `KNOWLEDGE.md` K40, K57, K64, K65, K67.

## Question

Theorem A0^(2) (double zero of W) needs (AX0_2) at stage 10, parts (i) (s != 0) and (ii) (s = 0), with h != 0 and real
(h, s). Part (ii) is exact over Q (M53, refereed). Part (i): parameters exactly (h, s) (g_2 is a guarded unknown, row
T2 gM - 1); mod p only. Task: (AX0_2)(i) at stage 10 exact over Q for all (h, s) with h s != 0, so that the computational
hypothesis of Theorem A0^(2) is fully exact. (Fallback: real (h, s), which is all Theorem A0^(2) needs.)

Measured (PRIOR_ART): the exact export over Q[h, s] along M53's path in 113 s, 45 equations in 6 unknowns, guards h and s
(no smaller core); square system 422; D of total degree about 250, bidegree about (248, 141); order degasc_rev 1.56e6
numerator coefficients, 176 s per prime, about 1-1.3k bits; every degree-ascending order shares the curve
C7 = (3h - 4s)(4h + 3s)(32h^5 + 32h^3 + 48h^2 s + 3s); the C7-free orders (rev, degdesc) are 7-9x larger: avoid them.
With C7 stripped, degasc_rev, degasc_r1, degasc_r3 have no common zero with s != 0 mod p (gcd of the resultants s^1755
at two primes); two orders are not enough.

## What to do

1. The export (113 s) checked against M34's original script at two primes for every polynomial used (K57).
2. Three certificates (orders degasc_rev, degasc_r1, degasc_r3) by M57's engine: 100-120 primes, about 17 core-hours in
   all, at most 3 workers on your cores; exact checks (flint + Singular, chunked by x-monomial if needed), negative
   controls.
3. Strip C7 exactly (check that it divides each D over Q) and close C7 separately: three one-parameter statements (its two
   lines and the rational quintic, M53's line tool), and the two non-real points 4t^2 + 1 = 0 on the quintic by a third
   order or a point certificate over Q(i) (or note that they are non-real, if you state the real version).
4. Lemma C in M57's form with the exact pair (degasc_rev, degasc_r1) (constant h-leading coefficients): exact local
   bounds at the origin, the 24 points on s = 0 with h != 0 and the 8 on h = 0 (removed by the third order), and [0:1:0];
   they must reach 1755 + ... and 12,018; then the gcd with the third resultant a power of s.
5. Controls: K64 (the stage-9 D's share a degree-200 curve; the stage-10 D's are prime to it); K57.

## Deliverable and stop

`swarm/M59/result.md`, `theorem.md`: (AX0_2)(i) at stage 10 exact over Q for all (h, s) with h s != 0 (or for real
(h, s), or off an explicit set), with a rerun script and hashes. Stop rules: more than 5e6 coefficients or 50 core-hours
per order (then one cluster request); C7 does not divide a D over Q; the triple gcd is not a power of s at your own second
prime; a checker above 3 GB even when chunked; the closure lemma not done within the lane (then report the exact status
off the curves); stop when your context is nearly used up.

## Practical

Model: Opus, effort max (Fable usage limit until 22 Nov). Cores 8-11 (at most 3 workers); 3 GB per run. Delete large
local files after use (the /tmp quota is 7.7 GB and shared). Singular may hang under the 3 GB ulimit at start-up: test
first.
