Last updated 2026-11-19 08:19 by the orchestrator (Claude Opus 5.5)

# M53: pilot for exactness over Q, one parameter: a complete one-parameter statement lifted from mod p to Q (round 8)

You are lane M53 (Claude). Rules: `rules/COMMON.md`, `rules/LANE.md`. Read also `PRIOR_ART.md` in this directory (it
re-scoped this lane; its measurements and its script `cert_line.py` in
/tmp/claude-1000/-home-d92-Code-mhd/541ae3de-4ea1-49a1-82a5-fd0bbacd32c2/scratchpad/prior_M53/ are your starting point:
copy what you need into your directory), `rounds/R8/STATUS.md` (rows (AX0)(ii), (AX0_2), (AX)(ii-b), (AX)(ii-a)),
`KNOWLEDGE.md` (K23, K40, K56, K57), X37 (`swarm/X37/`: chart B, the exact certificate on h0 = 0), M34 (`swarm/M34/`:
(AX0), its exporters, `cert_*`), M49 (`swarm/M49/`: the OCERT pipeline: fixed support and pivots, modular
interpolation, CRT, rational reconstruction, exact flint verification).

## Question

Most all-parameter results of (AX) are CLAIMs mod p. A proof needs them over Q. The prior-art check measured that a
two-parameter certificate for X37's chart B is out of reach as a pilot (about 1.8e6 coefficients, and no
fixed-support certificate has an exceptional locus made of guard factors only), but that on a LINE the method closes:
the gcd of the denominators from two pivot orders is a guard power. Task: build the reusable one-parameter tool and
use it to lift one complete one-parameter statement from mod p to Q, for all values of its parameter off explicit guards.

## What to do

1. Calibrate on chart B of (ii-a) along the line g0 = 6 (h0 free): an exact certificate over Q(h0) with fixed support
   and pivot columns (never CRT raw `lift` outputs: K23, X29), denominators from two pivot orders, their gcd a guard
   power; exact verification with python-flint; a second, independently written verifier (K40); a negative control.
2. Then lift one one-parameter statement that STATUS lists as mod p only, for all values of the parameter. Candidates
   (measure each first; M34's lift of one (AX0)(ii) slice did not finish in 15 min): (AX0)(ii) with h symbolic at
   stage 10; (AX0_2) with h symbolic; (ii-b) on 16 h0 + g0 = 0 only if the cluster job M31 LDvD2 (29623469) fails.
3. Write the method (`cert_line.py` and its pipeline) so another lane can apply it to further lines.

## Deliverable and stop

`swarm/M53/result.md` (and `theorem.md`): the calibration line exact over Q, one complete one-parameter statement exact
over Q (or the measured reason it does not fit), the tool. Stop rules: stop if the reconstructed degrees stay near N/2
(no convergence), or if the gcd of two pivot orders is not a guard power; one cluster request at most; stop when your
context is nearly used up.

## Practical

Model: Opus, effort max (Fable usage limit until 22 Nov). Cores 4-7; 3 GB per run; one heavy run at a time. msolve only
through `qslib.msolve` or `swarm/sw run`. Singular hangs at start-up under `ulimit -v 2000000` but runs under 4 GB: cap
its memory by polling RSS, not by ulimit (the `swarm/sw run` limit is 3 GB: test it first, ask the orchestrator if it
blocks Singular). Cluster requests: `rules/LANE.md` (`swarm/sw ask`).
