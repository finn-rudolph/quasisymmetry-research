Last updated 2026-11-19 00:19 by the prior-art checker of M43 (Claude Opus 5.5)

# M43 prior-art check: generic validity of (AX)(i) at O*, then the generic (AX)

Checks were run on scratch copies of `swarm/M42` (`.../scratchpad/prior_M43/`, scripts `tB`-`tJ4`): cores 16-19, each
run under 8 min and 0.2 GB, all processes ended. Nothing else was written in the repository.

## Closest earlier attempts

- **M42** (same question). Lemma 1 is ACCEPTED as a conditional; it is equivalent to "p0 is not in the closure of E".
  The symbolic stage-9 core, the B-faces and O* are exact. Everything at infinity except O* was removed only by
  syzygy rounds computed AT p0 (CLAIM; they do not lift, REVIEW verdict 7). The stage-10 family exists only at p0
  (REVIEW error 1). Weighted and toric closures fail (M31 Sec. 6, K41).
- **M31** `result.md` l. 27: the stage-9 degree is 536 at 142 random points. It drops only on four planes: h0 = s0 and
  4 h0 + 5 g0 = 0 (by 1), g0 = 2 h0 and 2 h0 + s0 = 0 (by 2). p0 lies on none of them. M42 `sink_num.py`: the escape
  on h0 = s0 goes to O* (numerical, one point). Symbolic (i) as one Gröbner run (M25 AX, M27 AXP1): undecided after 24 h.
- **Step 4 inputs**: M31 ((ii-b) exact off g0 (16 h0 + g0) = 0); X37 and its `REVIEW.md` ((ii-a): second target at
  two primes, exact on h0 = 0; first target nr2 open, AX11R running at one prime); M40 ((R) fails at isolated points).

**What is new**: the local analysis at O* with parameter dependence. Steps 1, 3 and 4 complete M42's open ends.

## Checks run here (exact unless said)

1. **O* is a triple point.** It lies on three of the six components of V(in_B F): C5, C6 and the sextic C2. This holds
   at p0 and three other points (mod 32003), and also for the 18 stage-10 B-faces. At O*(p) = (-32/g0, 0, 1, 0, 32/g0)
   the B-face Jacobian has rank 2 over Q(h0, g0, s0) (rank 3 at other points of C5); the rows of f1 and f3 vanish.
2. **The first Newton levels are degenerate for every p.** Chart: nr2 = 1, sigma = 1/nr2, tangent coordinates
   t = (s2, ni2 - 32/g0), normal part solved from two rows.
   - In the three cokernel equations the sigma term vanishes identically in p.
   - The sigma t and t^2 terms vanish at nine rational points: p0, three points of h0 = s0, the three other drop
     planes, two random points. The t^3 terms vanish at p0, (1, -2, 1) and (3, 5, 7).
   - With weights sigma : t = 2 : 1, at p0 and at (1, -2, 1) on h0 = s0:
     - the third equation (a combination of f0, f2, f4) starts at weight 4, the f1- and f3-equations at weight 5;
     - the f1 part is a linear form times the third equation's weight-4 part (a hidden syzygy);
     - the three initial forms have the same two common solutions at both points: (a, b) = (0, ±(-1372/61)^(1/2)) at
       sigma = 1.

   So the decision lies at weight >= 6, along these two directions. A first-order analysis, in sigma or in p - p0,
   gives nothing at any p.
3. **Stage 9 carries stage 10.** On the referee's line, the stage-<=9 polynomials of the L = 10 export are the symbolic
   stage-9 core, proportional one by one. The four stage-10 unknowns enter linearly. In the raw table (REVIEW
   `piv10`) their pivots are parameter-only monomials:

   | Unknown | Row | Pivot |
   |---|---|---|
   | s5v | T[5,1,0] | 7680 h0 g0^2 |
   | nr7 | T[3,0,3] | 322560 h0 g0^2 |
   | a7v, ni7 | D[1,0,5], D[3,0,3] (2x2 minor) | -13005619200 g0^5 s0 |

   So X10 (the raw zero set in U x A^N) very likely maps isomorphically onto a closed subset of X9 = V(F). Still to
   check: the triangular order after the stage-9 substitution (s5v also occurs in stage-9 rows).
4. **Symbolic syzygies are not free.** Round 1 on the five B-faces: 49 syzygies in 0.6 s at p0; over Q(h0, g0, s0)
   Singular had not finished after 7 min.
5. **Cost of step 1.** `M42/runs/coresym_L10.txt` reached 10 of 14 stage-9 pivots in 46 s (131k terms), then hit the
   3 GB limit. The referee's line run peaked at 16k terms (about 8x fewer) and ended with stage-10 polynomials of
   <= 4.5k terms (about 40k symbolic). Estimate: one core, < 2 h, 16-64 GB, uncertain by a factor of a few (the peak
   comes from the powers in the last four substitutions). Realistic: ask for 64 GB / 4 h and log RSS at every pivot.

## Assessment

The aim is sound. The plan has three gaps.
- **(a) Lemma 1 needs all of infinity over p0 cleared for the family, not only O*.** C1-C6 need p symbolic too. At
  smooth points a local first-residual argument works; C1 n C5 (and at stage 9 all of C1) need more.
- **(b) The stage-10 core is off the critical path.** By check 3, (a) at p0 alone gives Lemma 1's conclusion if the
  closure of X9 has no point at infinity over p0. That is expected: D(p0) = 536 = D at 142 random points, with 536
  simple points at p0, so no sheet escapes over p0 (CLAIM; non-dominant components aside). So O* blocks certificates,
  not (as far as anyone can tell) the statement. Lines through p0 test nothing: X10 is finite on a line, and for X9 the
  answer is the known D(p0) = 536. So REVIEW open end 3's first test is empty.
- **(c) "Parameters to first order around p0" is the wrong tool.** The structure at O*(p) is uniform in p (checks 1-2),
  so expand with p symbolic in a frame that moves with O*(p).

**Target at O*.** Along each of the two candidate directions the formal branch is fixed by the two non-degenerate
equations. Restrict the syzygy-corrected f1-equation to it, and let phi_k(p) be its first coefficient that is not
identically zero.
- Required: phi_k(p0) != 0, and no other weight vector gives an initial system solvable at p0 (full Newton
  polyhedron).
- Positive control: h0 - s0 divides phi_k.

**Step 3** is needed in every outcome and is independent of the rest: K23 (a) (a minimal unit subset mod p, then a lift
over Q checked by flint and Singular), or a written map to X29's model.

**Step 4** is complete once the exceptional set is written out:
E' = cl(E_i) u {h0 g0 = 0} u ({s0 = 0} x (E_iia u E_iib)), where E_iib contains 16 h0 + g0 = 0. Part (i) covers s0 != 0;
(ii) covers only the plane s0 = 0. Missing:
- (ii-a) is a CLAIM mod p at best (first target open: AX11R). Exact generic (ii-a) would need its own exact slice and
  properness argument; neither exists, and the symmetric component lies in X10.
- E_i is not explicit.
- Theorem 1 itself is proved only in outline.

## Expected failure mode

The degeneracy at O* is deeper than one Newton level: nothing below weight 4, a hidden syzygy at weight 5, and the
same candidate directions at p0 and on h0 = s0. The lane may spend its budget on one weighted blow-up after another
with symbolic p, as M31 and M42 spent theirs on weights and rounds, and still lack the rest of infinity. Second risk:
the lane waits for the cluster core.

## Cheapest decisive first test (about an hour; started here)

Use stage 9 at rational points (later p symbolic or interpolated), starting from `tJ3.py` and `tJ4.py` in the scratch
directory. The Newton iteration gains one weight per pass, so take it to weight >= 7. Compute phi_k at p0, at three
points of h0 = s0 and at two random points.
- Pass: phi_k vanishes on h0 = s0 and not at p0.
- Fail: phi_k vanishes at p0 too, or everywhere. Then allow one more level at most, and stop O*.

## Recommendation

**Launch with the changes below.**

## Corrections to the brief

1. Step 2: clear ALL of infinity over p0 for the family (O* and the six components), with p symbolic. Rounds computed
   at p0 do not count.
2. Work at stage 9 first: X9 proper over p0 plus an exact (a) is enough (check 3). Submit step 1 but do not wait for it
   (it is a fallback that adds equations at O*). Drop "lines through p0" as a branch test.
3. Replace "parameters to first order around p0" with "p symbolic, frame moving with O*(p)". Give the lane checks 1-2
   and the target phi_k. Positive control: h0 = s0. Run `sink_num.py` on the other drop planes first, to see which of
   them escape to O*.
4. O* is exact (M42 2.2 (d)); only its survival in the rounds is a CLAIM. A locus of branches that avoids p0 is
   success. "The obstruction is real" means a branch over p0. Time-box: after two levels with no non-degeneracy at
   p0, stop and report.
5. Do step 3 first (on the cluster if needed).
6. Step 4: (ii-a) is not generic yet. Write E' explicitly, with the evidence for each piece. Never write "Theorem 1 off
   a proper algebraic set" without "(ii-a) mod p" and "Theorem 1 in outline".
