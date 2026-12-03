Last updated 2026-12-02 21:15 by the referee of the brief writer's first test (Claude Opus 5.5)

# X74 review: the first test of "X72's Section 12 mechanism at a tokamak reference" (not launched)

Scope. The brief writer's first test and recommendation in `BRIEF_NOTES.md` (no `BRIEF.md`). The lane as posed: X72's
pressure mechanism at Solov'ev c = 2 with X25/X26, the resonant divisors n + m iota as the obstacle
(`swarm/X72/REVIEW.md`, next step 1, open question 3). Read: `BRIEF_NOTES.md`, `brief/rank_scan.py`,
`brief/rank_sample.py`, `brief/solovev_iota.py` and outputs, `swarm/X18/theorem.md` Sec. 1-2 (Theorem 1, (H), the
symmetric family), the graph facts 795c032a, bc834f11, 2abeef12.

Reruns on cores 12-15 (`SW_THREADS=1 swarm/sw run X74 swarm/X74/review/<script>`), outputs in `review/`:

| script | output | time | result |
|---|---|---|---|
| `rank_scan.py` (10 points, L = 9, 10, 11, p = 40009, 40031) | `rerun_rank_scan.txt` | 47 s | identical (timings aside): nullity 58, 63, 68 = 5L + 13 everywhere |
| `rank_sample.py` (64 points, L = 9, p = 40009) | `rerun_rank_sample.txt` | 26 s | identical |
| `solovev_iota.py` | `rerun_solovev_iota.txt` | 1 s | identical |

## Verdicts

1. **At X25's Solov'ev c = 2 seed, the stage-L Jacobian of the full MHS one-system has nullity exactly 5L + 13 at
   all 74 tested points** (L = 9, 10, 11 on the 10 scan points at two primes; L = 9 on 64 sampled points), including
   four points of the midplane z = 0 (G = 0), the magnetic axis (1, 0) (dp = 0), and points near the second branch
   of {G = 0}. **ACCEPTED (exact)**, one engine (X18's `linearize.jacobian`, X25's `seed`, both ACCEPTED in their
   reviews). Mod p the rank is a lower bound for the rank over Q, so the nullity over Q is at most 5L + 13; it is at
   least 5L + 13 by verdict 2's closure argument (the Zariski tangent space of the symmetric family at the point lies
   in the kernel and has dimension at least the family's local dimension). Scope: these points only, Solov'ev c = 2
   only.
2. **Nullity 5L + 13 gives local rigidity at these points although (H) fails there.** **Accepted in outline.** The
   notes' argument, made precise: the symmetric jets Sym_L lie in Z_L; the reference jet j0 at a non-(H) point is a
   limit of regular symmetric jets (Solov'ev's jets at nearby points with G != 0), so Sym_L has local dimension
   >= 5L + 13 at j0; rank J_L(j0) = n_L - (5L + 13) puts Z_L near j0 inside a manifold M of dimension 5L + 13 (over C,
   Z_L is then smooth there and equal to M). **Missing for ACCEPTED:** that the real set Sym_L fills a neighbourhood of
   j0 in M, not only one side of the non-(H) set. A route: Sym_L is closed near j0, it is open in M at regular jets
   (X18 (1)), and each local component of M minus the non-(H) set contains a regular symmetric jet (for G = 0, the
   jets at (R, +eps) and (R, -eps)); connectedness then gives (1) at j0. Alternatively, a parametrization of Sym_L of
   rank 5L + 13 at j0. X18's own proof uses (H) for the representation of symmetric germs (`theorem.md` l. 67), so
   this step is genuinely new and must be written.
3. **iota of Solov'ev c = 2 falls monotonically from 4 sqrt 2 = 5.657 on the axis to 0.31 at psi = 0.95; G vanishes
   on the whole midplane.** ACCEPTED. q(s) = (sqrt 2 / (8 pi)) int (1 + sqrt(s) sin t)^(-3/2) dt agrees with contour
   quadrature to 20 digits (rerun). Monotonicity has a one-line proof: x -> (1 + x)^(-3/2) is convex, and
   sqrt(s) sin t is a mean-preserving spread in s, so q increases strictly. G = -8z(...)/R^2 is exact (sympy).
4. **"The resonant divisors are not the obstacle at this reference"; the smooth neighbourhood theorem at Solov'ev
   c = 2 reduces to one certificate** (criterion at every point of {psi <= psi_b < 1}, then openness, compactness,
   connectedness, C8's propagation lemma or the flux-normalized generator, X25 for the rotation). **CLAIM (a plan).**
   Each step is plausible; the missing pieces are named in the notes: the criterion on the whole region (74 points
   are samples), verdict 2's step at non-(H) points, and C8's lemma (not refereed). The first sentence is right in
   the sense that matters: nothing in the pointwise route involves periodicity or the divisors.

## Errors and overstatements

- `BRIEF_NOTES.md`, First test, "These ranks are exact over Q at these points ... X18's family supplies the matching
  upper bound, as in X25": at non-(H) points the matching bound (nullity >= 5L + 13) does not come from X18 (whose
  family count assumes (H)) but from the closure argument in verdict 1. The statement is true; the reference is not.
- "So N_L is a manifold of the kernel's dimension, and X18's implicit-function step applies": over R this needs
  verdict 2's missing step. The notes flag it ("the write-up must check it").

## Relation to the graph

Proposed note on bc834f11 (near-symmetry rigidity, Solov'ev c = 2), new evidence:

> X18's stage-L criterion (nullity of the full one-system Jacobian = 5L + 13) holds at Solov'ev c = 2 also off X18's
> (H): at four midplane points (G = 0), at the magnetic axis (dp = 0), and at 69 further points (64 random
> points with psi < 0.95; L = 9, and L = 9, 10, 11 on 10 points), exact mod 40009 and 40031 (X74 first test, refereed:
> `swarm/X74/brief/rank_scan.txt`, `rank_sample.txt`; `swarm/X74/REVIEW.md` verdict 1). Rigidity at those points
> follows in outline (verdict 2; the real-set step is missing). The smooth (non-analytic) neighbourhood theorem at
> this reference would follow from the criterion on all of {psi <= psi_b}, by compactness: open, a certificate.

The last sentence could instead go on Q9 [06d4c149] (non-analytic fields) as an open item.

## Does the test stop the lane?

Yes, as posed. The lane would have spent its time on Fourier estimates through the resonant surfaces; at this
reference the pointwise jet route needs none, and iota is strictly monotone, so the referee's first target (a shell
without rational surfaces) is empty. Its best possible result is a neighbourhood theorem, which leaves every
counterexample at finite distance from Solov'ev untouched (the notes' critic's test is right); for analytic
equilibria X25/X26 already give it. The target itself (smooth rigidity near Solov'ev c = 2) is not settled by the
test; it is reduced to a certificate and a short write-up, which is not a lane. The drop stands.

## Alternative route

- The certificate of verdict 4 has a structural form. The seed is Solov'ev's Taylor jet at (R, z), so the
  Jacobian's entries are rational in (R, z) (I did not check the denominators in the code), and the set where the
  stage-9 criterion fails is an algebraic subset of the (R, z) plane: at most a curve, since the rank is maximal at
  all 74 points. Compute it: on a few random lines R = a + b s, z = c + d s, the rank over
  F_p[s] and the s where it drops give the curve's degree and its points; then check that it misses
  {psi <= psi_b}, or raise L where it does not. This replaces a grid with validated singular values. It is a 1-2 h
  task with the X25/X18 code, together with writing verdict 2's step and refereeing C8's lemma.
- The notes' option 1 (exceptional tokamaks, Q6 [f67de93b]) is the only place near a tokamak where a branch could
  start, and where the divisors would do real work. I agree it is the better lane, with the risk the notes name.

**Verdict: first test reproduced (ranks exact, ACCEPTED); rigidity off (H) accepted in outline; the reduction to a
certificate CLAIM. Drop stands.**
