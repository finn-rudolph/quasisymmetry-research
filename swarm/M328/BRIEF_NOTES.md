# M328 brief notes

**Closest earlier work.**
- **M297 and its referee** ([result.md](../M297/result.md), [REVIEW.md](../M297/REVIEW.md)). A local two-end
  exclusion of the divergent full-speed end. For 21 it is complete mod 65537 for every $n$, except six guard
  polynomials; for 25 it is sampled. Nothing in characteristic 0, nothing readable, no Lean cost. The referee's
  next steps 3 (certificate size) and 4 (short form) are this lane.
- **X165's endpoint** ([endpoint.md](../X165/endpoint.md)). The one-end short form in 28: two comparisons with
  closed-form coefficients. This is the model.
- **ClockOrdinaryPoleDivergentCheck** ([CALCULATIONS.md](../../lean-pressure/CALCULATIONS.md) §25). The Lean
  check already in use for a local divergent-end projection in 25, with $Q_2,C,M,N$ through orders 6 and 3. Its
  8,417 s recorded maximum is the best calibration for the Lean question.

**What is new.** A readable form of M297's lemma. An exact statement for all $(g,n)$. A Lean estimate.

**First test.** About 55 min on cores 12-13, all over $\mathbb F_{65537}$
([brief/first_test.txt](brief/first_test.txt)).
- *Deletion filter* at order 4 on the real and imaginary parts of the two-end coefficients, at six samples of
  $(T,n)$. One real part per row and order suffices: $\mathrm{Re}\,M_{2,3,4}$ and $\mathrm{Im}\,N_{0..4}$ for
  real $T$, with the part alternating in $m$ for imaginary $T$. The other half is weak (dim 10 with $R,Q,C$).
- *Guarded elimination* with $T$ and $n$ symbolic, on this half. The profiles enter the residual only through
  $W=nI_2$ and $u=e_{22}-\frac32e_{04}+\frac18\mathrm{pp}_2$. So the residual is three plane curves at order 4
  and four at order 5. At order 5 their elimination ideal in $(\mu,T)$ is $f_{30}(T)$ times a zero-dimensional
  ideal.
- So a short form very probably exists in structure for 21: about 8 real conditions and two unknowns. Not yet
  known: its size in characteristic 0, and whether it is readable.
- One run was unfinished: the full order-4 residual with $\mu$ symbolic (msolve, 900 s timeout).

**Likely failure point.**
1. *Size in characteristic 0.* The plane-curve coefficients carry $T$-degree 40–66 after pseudo-division, and
   the generators of the elimination ideal have degree 64 in $T$ and 34 in $\mu$. A resultant certificate may
   be correct but not short. A better chart or the removal of guard powers may fix this; it may also not.
2. *The finitely many extra $(\mu,T)$ points* of the half system, and the roots of $f_{30}$, need the other half
   or the full order-5 test. This is the same exceptional set as M297's, and it must be closed explicitly.
3. *The Lean question is decided in 25, not 21.* The 21,600 s are 25's. If 25 needs $A$ and $\mathcal B$
   (5,817 and 16,964 terms) at order 6 with pairs, the Lean cost of the expansion may exceed the saving, whatever
   the certificate. The calibration (8,417 s for $QCMN$ through orders 6/3, one end) suggests a few thousand
   seconds even for 21's order 5. That is a guess, not a measurement.

**Recommendation.** Launch.
- The first test turns "is there a short form" into a concrete reduction for the lane to make exact. The answer
  is what the user asked: whether M297 is a conceptual simplification, and whether Lean can gain.
- It serves the round's aim (simpler proof, lighter build) directly, and it decides whether the 25 K–Q saving can
  be booked.
- **Changes against the problem as given.**
  1. I state that order 4 decides only generic $(g,n)$ (M297's $g=-1/2$ is consistent at order 4), and ask for
     the complete form, which needs order 5.
  2. I add the remark that the conjugate end is the reality of the profiles at one end, so Lean needs a single
     expansion. This is my observation and the lane must check it.
  3. I make the Lean estimate concrete: expansion against certificate, with the existing modules as calibration.
  4. For 25 I ask at least for the cheap structure test at samples: which rows and orders, and whether $A$ and
     $\mathcal B$ are needed. The user's 21,600 s question turns on 25.
- **For the user.** Their questions (simplification? faster than 21,600 s?) can only be answered fully from 25.
  21 is the pilot.
