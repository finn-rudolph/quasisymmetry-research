Last updated 2026-11-18 22:53 by M42 (Claude Opus 5.5)

# M42 result: generic validity of (AX)(i) over Q: not proved; reduction proved; obstruction located

Brief: `MISSION.md` (task (A) for part (i), time-boxed; (B) optional). Statements and proofs: `theorem.md`.
Evidence words as in `rules/COMMON.md`. Nothing refereed.

## Outcome

(A) for (i) is NOT proved. It stops exactly where the prior-art check expected (the excess at infinity), but the
excess is now located: after two rounds of degree falls, everything at infinity is removed except ONE structural
point O* = {s1 = -ni2, nr3 = 0, s2 = 0, nr2^2 = g0 ni2 / 32} (a B-orbit of the weighted projective closure P(1, B),
B = (2, 4, 1, 3, 2) on (s1, s2, nr2, nr3, ni2)), at which first-order (residual / cleanness) arguments fail both for
the stage-9 cover and for the full stage-10 system. Numerically, the stage-9 point that escapes on M31's drop plane
h0 = s0 goes to O*: O* is a genuine sink, not an artefact of the compactification. Phase 2 ((ii-a)) not started; (B) not done. Files: scripts in swarm/M42/ (list in NOTES.md), runs/coresym_L9.json.gz
(the symbolic core; regenerate with `core_sym.py 9`, 8 s), runs/*.txt.

## Results

| # | Statement | Evidence | File |
|---|---|---|---|
| 1 | Lemma 1: if the closure of the stage-10 family in U x (compactification) has empty fibre over p0, then the exceptional set E of (i) lies in a proper Q-closed subset. Generic validity needs NO degree lemma for the stage-9 cover (the brief's route is a special case). | proved (short proof, not refereed) | theorem.md Sec. 1 |
| 2 | Symbolic stage-9 core: 5 polynomials in (s1, s2, nr2, nr3, ni2) over Q[h0, g0, s0], guards g0, s0, h0; specialised at p0 = (1, -2, 3/2) proportional to the slice core, same supports (no coefficient vanishes at p0). | exact | core_sym.py, check_p0.py, runs/coresym_L9.json |
| 3 | MV of the generic supports = 628; with s1 = u - ni2: 618; other partial eliminations 628-629. | exact (MixedSubdivisions) | mvtest.py, mvpart.py |
| 4 | B-face structure for ALL p: the 5 B-faces vanish identically on C1 = {nr2 = nr3 = 0, s1 = -ni2}; restricted to {nr3 = 0, s1 = -ni2} their gcd is h0 nr2 (4 g0 s0 s2 + 96 nr2^2 ni2 - 3 g0 ni2^2) (so they vanish on C5); for w = B - eps e_nr3 the facial system has a curve of torus roots, so by Bernstein's theorem B the torus root count is < 628 for every p with h0 g0 s0 != 0: no BKK / toric certificate exists in these coordinates. O* and C1 n C5 explicit for all p. | exact (flint gcd, symbolic p) | comps_sym.py, face_nr3.py |
| 5 | At infinity of P(1, B) at p0: six components (C1, C5, C6 = {nr3 = 0, ...}, a degree-6 torus curve, two torus orbits); identical dims/degrees at 3 further points. The 18 stage-10 B-faces vanish on exactly the same six components. | CLAIM (mod 32003) | bzero.py, bcurve10.py |
| 6 | Weighted closures: for all w in {1..5}^5 the w-top forms of the core, and of all 18 stage-10 polynomials, have common zeros of dimension >= 2 at p0; the same for w in {1..6}^5 in the coordinate u = s1 + ni2. | CLAIM (mod 32003) | wscan.py, wscan10.py, wscan10u.py |
| 7 | Syzygy rounds (degree falls) at p0: stage-9 core reaches the true B-initial ideal (vdim 536) only in round 5 (1232 generators), O* surviving rounds 1-4; stage-10 system: after round 2 only O* is left (also at (3, 5, 7), where O* has nr2^2 = 5 ni2/32 as predicted by 4). | CLAIM (mod 32003) | rounds_p0.py, rounds10.py |
| 8 | 5-subsets of the 18 stage-10 polynomials: MV from 385 up; none can be Bernstein-generic (every polynomial's B-face vanishes on the B-torus curve). | exact reasoning + MV exact | sub10.py, runs/mv10sub_p0.json |
| 9 | Slice at p0 in this system: char-0 RUR (msolve -P 1; T = ni2, deg w = 536, d = w'); modulo 1000000007 and 998244353: w squarefree, F(p0) vanishes on it, Jacobian coprime to w (536 simple points), gcd(w, 13 stage-10 polynomials) = 1. Exact Q verification too slow (w not monic). | CLAIM | rur_p0.py, rur_check_modp.py, runs/rur_check_p0.txt |
| 10 | O* is where the stage-9 point escapes on the drop plane h0 = s0 (largest real root at p = (1, -2, 1.001) within 5e-3 of O*). | numerical | sink_num.py |

## What failed and why (candidate DEAD entries)

- Weighted-projective and toric (Bernstein) properness for the stage-9 core and for the stage-10 system, in the
  coordinates (s1, s2, nr2, nr3, ni2) and with s1 = u - ni2: the B-limit has a structural curve of solutions (exact for
  all p, result 4); the stage-10 B-faces add no condition there (result 5). Scope: weights in {1..5}^5 / {1..6}^5, mod p
  at p0; the Bernstein part is exact for all p.
- Square subsystems or generating sets without top cancellation: never Bernstein-generic (result 8).
- Gröbner degeneration with symbolic lifting: needs 5 rounds (stage 9) or > 2 rounds (stage 10) of syzygies with p
  symbolic: a Gröbner computation over Q(h0, g0, s0) of the size that failed on the cluster.
- Rank-semicontinuity tricks (Macaulay matrices at p0): wrong direction for degree falls (left kernels jump up at
  special points); any certificate must carry symbolic information on the cancellations at infinity.

## Open ends (for a successor)

1. Local analysis at O* (theorem.md Sec. 5): chart sigma = 1/nr2, U = (s1 + ni2)/nr2^2, S2 = s2/nr2^4, N3 = nr3/nr2^3,
   V = ni2/nr2^2 - 32/g0; C5 is a smooth curve through O*; expansions to a few orders in (sigma, V) and first order in
   p - p0 (cheap by elimination over Q[dp]/(dp)^2), then a Newton-polygon analysis of branches with sigma != 0. If no
   branch reaches O* as p -> p0, Lemma 1 with the two symbolic syzygy rounds (or local versions of them) proves (A).
2. Numerical (`sink_num.py`): the point that escapes on the drop plane h0 = s0 goes to O* (at distance 10^-3 from the
   plane the largest real solution, |nr2| = 4.4e9, sits within 5e-3 of O* in B-chart coordinates). So O* is a genuine
   sink; a local analysis there must produce the factor h0 - s0. Other drop planes not tested; the exact closure
   computation (`sink.py`, Singular saturation) gave no answer in 25 min.
3. Generic B-degrees of the 13 stage-10 polynomials (needed in Lemma 1 (b) with stage-10 elements): symbolic stage-10
   elimination exceeds 3 GB; a support-propagation bound would do.
4. (B) not done: J along L has no square triangular block structure (stage 5: one condition, four new unknowns s0, s1,
   nr2, ni2; s0 in every row); the coefficients of the top-level columns of each stage lie in Q[h0, g0] (a-free),
   lower columns depend on a2..a6 (`linL.py`). Sigma needs a fraction-free elimination over Q[h0, g0, a].
5. Exact (Q) verification of the RUR at p0: use a monic transform or interval (arb) certification of the 536 roots.

No cluster requests pending.
