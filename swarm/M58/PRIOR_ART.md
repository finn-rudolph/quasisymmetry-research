Last updated 2026-11-19 14:12 by the prior-art checker of M58 (Claude Opus 5.5)

# M58 prior-art check: (AX0_M)(ii), M = 3-5, exact over Q by M53's chain

All measurements are mine: cores 18-19, each run under 10 min and 1.5 GB, scratch copies of M55's `ax0_q.py`,
`cert_line.py`, `mkline_mem.py` (not in git). "mod p" = 65521 unless said.

## The statement (M34 `theorem.md` Sec. 5, `ax0_par.py`)

- Jets: real invariant stage-L jets with second jet (0, h, 1, h, 2s - h) and s = 0. g_1 = ... = g_(M-1) = 0 are
  appended as equations, and g_M is guarded (T2 g_M - 1). **One parameter: h.**
- Stage: **L = 3M + 4 = 13, 16, 19**, because Lemma F0^(M) needs s, U = O(X^(2M)). Stage 10 is wrong here. The M48
  referee's stage-10 restatement concerns M = 1 only.
- Targets for M = 3 (17): ay, az, s1-s5, uy3-uy7, uz3-uz7. Theorem A0^(M) assumes h(x0) != 0, so the guard h costs
  nothing.
- Earlier evidence exists for M = 3 only, at 65521 only (msolve, 2 min per slice): (ii) on 4 h-slices, (i) on 3
  (h, s)-pairs. There is no symbolic run, no second prime and no second engine. The referee graded it CLAIM, not
  rerun. **M = 4, 5 were never run.**

## Closest earlier attempts

- M53 Theorem 2: (AX0_2)(ii) at stage 10, ACCEPTED. Same exporter path, chain of six links, link 1 square 981.
- M55: M = 1 at stage 10. Link 1 square 5460, deg D about 1000: cluster (L1CERT, pending).
- M34 AX0M2 (cluster): msolve with h symbolic, M = 2 only.

## Measurements (M = 3)

| Object | Result |
|---|---|
| Direct stage-13 export, h symbolic, mod p (M34's elimination) | levels in 100 s (214 equations, 208k terms, 32 unknowns); `lin_eliminate` unfinished at 600 s |
| Raw stage-13 system at one h | Singular std 14 s: all 17 targets in the ideal. Membership lifts of the first five coordinates: over 60 s each |
| Stage 13 at a fixed h (constant pivots, 3.5 min) | 200 equations in 17 unknowns, 8 vanishing coordinates. First lift 233 terms; after 4 are zeroed, 69-1589 |
| **Stage-12 export over Q**, h symbolic (6.4 min, 0.19 GB) | 131 equations in 13 unknowns, guard **h only**. Exact: every target except uy7 vanishes when k3v3, k4v4, k3v1, k4v2, k5v1, k6v2, k7v1 = 0; uy7 = k8v2 |
| Stage-12 chain (`cert_line`, one 31-bit prime) | Link 1 (k3v3): support 49, square 41 x 41, deg D 46 / 52 / 52 (degasc / rev / degasc_lex), <= 800 coefficients. Links 2-7: support 1-2, D = h^4, h^5 (h^2+1), 1, h, h^3, h^5 |
| Link-1 gcd over three orders, at 65521 and a 31-bit prime | h^8 times one degree-12 non-guard factor, which contains (h^2+1)(4h^2+1)^2. At the 7 F_p-roots tested, all seven coordinates are in the ideal: **artefacts** |
| K64 control: stage 12 at one h | uy7 is not in the radical |
| **Stage 13 with the eight stage-12 targets killed** (`--kill ay,az,s1,uy3,uz3,uy4,uy5,uy6`; 6.9 min mod p, 8.6 min over Q) | 222 -> 8 equations in (h, k5v0, k9v2), guard h. **Exact over Q: each equation = rational constant x k9v2 x gM; uy7 = constant x k9v2** |

## What is new

A staged route. Stage 12 forces every target except uy7. Once those targets are killed, stage 13 reduces to one line
of algebra: gM k9v2 = 0. The chain is tiny: link 1 is 41 x 41, against 981 for M = 2 and 5460 for M = 1. It runs
locally in minutes; no cluster job is needed.

## Expected failure mode

- **The shared degree-12 factor of link 1.** Its roots outside F_p (two quadratics, or two cubics mod 65521) are not
  checked. Fix: M53 step 6 / M55 `supp_root.py`, or another coordinate order.
- A genuine stage-12 exceptional h would be invisible to slices (M = 1 at stage 9 had 1554). There, use the direct
  stage-13 route with a point check over Q(root).
- **The truncation step** (a stage-13 jet is a stage-12 jet) must be written out. In `ax0_par.py` the stage-12
  compatibility rows are a subset of the stage-13 rows. M55 Part B uses the same step at h = 0 (unrefereed).
- **Second engine (K57):** M35's adapted engine is untested at L = 12-13. M34 had an L = 12 adapted run that went
  over 15 min. Budget one slice.

## Cheapest decisive first test (about 1 h, local)

1. Stage-12 export over Q, plus the K57 check against M34's original `ax0_par.py` at two primes (also for the
   `--kill` export).
2. The seven links in two orders each, flint + Singular, with supp_root on link 1.
3. The killed stage-13 export over Q and the division check.

If link 1's gcd reduces to a power of h, (AX0_3)(ii) is exact.

## Value

Low.
- Closing (ii) for M = 3 changes only the (AX0_M) row.
- Theorem A0^(3) also assumes part (i), which has two parameters and only 3 slices at one prime.
- Theorem A0 itself (M = 1) still waits for (AX0)(i) and for L1CERT.
- Theorem D uses M >= 2 only for a field whose W vanishes to order >= 2 at both crossings, on every symmetry line.
  That case is non-generic.

No line of the main-implications table changes.

## Recommendation

**Launch with the changes below**, as a short lane: M = 3 by the staged route. Drop M = 4 and 5.

## Corrections to the brief

1. Stage 3M + 4 (13, 16, 19), not 10. The K64 control is stage 12 with target uy7.
2. M = 4, 5 have no evidence at all. The STATUS "slices (M34)" holds for M = 3 only, at one prime.
3. Do not export stage 13 directly. Certify the seven coordinates at stage 12, then kill the eight targets at stage
   13 (M34's original has `--kill`).
4. The stop rule "gcd not a guard power after three orders" fires falsely here: link 1 has the same artefact factor
   in three orders. Try supp_root or another order first. Stop only if a point computation finds a jet.
5. List the exceptional h explicitly. Non-real ones (h^2 + 1, 4h^2 + 1) do not touch real jets, but state them.
6. M = 4 is measured. At stage 15, h symbolic, without elimination, the levels take 63 s and 164 s (188k and 409k
   terms), and level 15 is unfinished at 590 s (1.4 GB). So stages 15-16 with elimination need hours and probably
   more than 3 GB. M = 5 (stages 18-19) is out of reach. Drop both, or make them a separate cluster request.
