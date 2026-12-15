# X216 · Critical orbit estimates for statement 39

## Result

I proved **`QS.CoreZero.Background.critical_gain`** in
[CoreZeroOpen](../../lean-pressure/QS/Proofs/CoreZeroOpen.lean). Its type is
unchanged. The proof has no open lemmas. I found no mathematical GAP
and propose no change to any frozen statement. The separate
`pressure_elimination` calculation belongs to X217.
There are no changes to the vacuum project.

## Verification

The proof is complete at `146e89e`. The full audit ran on `7e0db32`,
which adds a status note to the same Lean tree. These are internal checks.

* `swarm/sw lean-pressure X216 lake lean scratch/X216Axioms.lean`
  built the theorem's actual module. To reproduce the test, import
  `QS.Proofs.CoreZeroOpen` in a scratch module and use `#check` and
  `#print axioms` on `QS.CoreZero.Background.critical_gain`. Both the
  direct test and the package audit report only `propext`,
  `Classical.choice` and `Quot.sound`.
* `SW_TIMEOUT=3600 SW_MEM_GB=4 swarm/sw lean-pressure X216 check.sh`
  passed with exit 0, all registered hashes intact and zero forbidden
  constructs. The status table lists only
  `QS.CoreZero.Background.pressure_elimination` under
  `QS.ZeroHessianRotation.proof`. The package permits existing named
  placeholders. Statement 39 as a whole remains open in this worktree.
* `git diff --check 3369d62..HEAD` passed. The sandbox makes the worktree
  index read-only to `swarm/sw sync X216`. I committed the named files
  with Git before syncing. Sync updated the heartbeat and its redundant
  staging step reported the read-only index.

## How to read the proof

All the new modules live in [QS/Proofs](../../lean-pressure/QS/Proofs/)
with prefix `CoreZeroGain`. Lemma names below are relative to
`QS.CoreZero.Orbit`. Read `Run.gain` in [Assemble](../../lean-pressure/QS/Proofs/CoreZeroGainAssemble.lean)
and `Run.pressure` in [Pressure](../../lean-pressure/QS/Proofs/CoreZeroGainPressure.lean) first.
The latter supplies the local differential identities
for the orbit estimates. It does not use the final rotation statement or the
amplitude elimination theorem.

**Fit and measurement.** Fix an arbitrary departing sequence. For each initial
point use X196's fit there throughout its period. Fields depend separately on
the point defining the fit and the spatial point. Every spatial operator acts
on the latter. This covers the angular means and all differentiated flow
identities. This avoids changing to X168's harmonic fit. Changing the phase
in the critical point hypotheses only tests the background coefficients.
In the measured mode the scalar is
\(v=V\cdot N\) with moving normal, while the iterated directions are frozen
at the evaluation point. **Frozen**, **Projector** and **Compare** recover
the exact complex functional, including the factorial, from the two harmonic
slots modulo lower derivatives. The proof uses the transverse recurrence
starting at slot two, so the two trace terms are retained.

**First descent.** I used the idea in [X196's continuation](../X196/continuation.md)
of weakening the intermediate goal. It suffices to show
\(M_4=o(M_{14})\) once. On a countersequence \(M_{14}>0\), extract a limiting
core point and apply X196's recovery through order 13 with scale
\(1/M_{14}\). To make the strain errors small, transport the one-form
\(n\,d\Psi\) directly. Here \(n\) is the angular current defect.
The drift \(|B|^2K-(B\cdot K)B\) vanishes through first order on the core.
Induction and the zero mean give the relative estimate through order 11.
X196's periodic cylindrical argument at weight nine then controls all
variation jets through order four. See **Drift**, **Improve**, **Shift**, **Limit**, **Seed**.
This avoids a separate compactness argument for each high derivative.

**Means and real traces.** Following [X168/orbit](../X168/orbit.md), take
\(X=N\), \(Y=L\) as differential operators and
\(\Delta=X^2+Y^2\). The two real representatives are
\(E_j=X^{j-2}\Delta (U\cdot L)\) and
\(F_j=q_0 X^{j-2}\Delta (V\cdot L)\), where
\(q_0=(B\cdot K)/|B|^2\) at phase zero. Only the mean of the first
is needed. The order-zero divergence equation yields recovery under
integration without derivative loss. A weighted rotating primitive and
commutation past the trace give \( |\int E_j|=O(M_{j-1}) \) for each
fixed \(j\ge5\). See **Tight**, **PrimitiveRate**, **Mean**. Coefficient
variation errors of size \(O(M_4)\) go into every pointwise lower bound.

**Pressure equations.** The calculation follows [X154/zero_hessian](../X154/zero_hessian.md)
and the moving frame equations used by X168. **Fifth** treats the first
magnetic derivative. For the next two use one field identity
(`Run.Relation`, **Relation**) with a controlled magnetic derivative of
its remainder. Keep the diagonal coefficient \(c^2/|B|^2\) explicit,
where \(c=XH\) for total pressure \(H\). To get the core coefficient conditions,
compute the longitudinal brackets by orthogonality and differentiate
\(D_B K=D_K B\) once transversely, using
\(D^2 K=0\), stationarity of \(p\) and pairing, and the vanishing
transverse block of \(DB\) at the core. See **Generator**, **CoreFrame**.
**Sixth** and **Seventh** project the resulting identities. The lower-order
constant in the last estimate is independent of the small error tolerance.

**Second descent.** Set \(a\) equal to the initial shear modulus and
\(k=|Y(Y\Psi)|\) at that phase. For \(k\ge a\) use the quadratic real row,
and for \(k\le a\) use the linear row and periodic integration by parts.
In both cases `Level.Bounds.weight` in **Step** gives
\((a+k)k\|E_{j+1}\|_2\lesssim M_j\). In the second transport equation
the multiplier of this quantity tends to zero, since the binormal drift
is \(o(a+k)\). Arbitrarily small \(k\), including zero, is allowed.
[Ladder](../../lean-pressure/QS/Proofs/CoreZeroGainLadder.lean) combines control of the two real traces with both harmonic
responses. It gives \(M_j\lesssim M_{j-1}+a^2 M_{j+1}\) for
\(5\le j\le16\), as well as control by lower mass and the harmonic pair.
Monotonicity and the first descent absorb the lower masses for orders
14 through 16. This proves the stronger gain with the shear at phase
zero. `Run.high` takes one common positive constant and compares with every
maximizing phase. This step requires no division by a shear or a mass.

## Reuse

The only components of `Departing` used in the proof of the estimates are
`base` and `crit` (including `Departing.point`, which follows from `crit`).
In particular the scale in the first descent is positive by failure of a
little-o bound and monotonicity. A local generalization could quantify over
`z` with just `(∀ i, z i ∈ W)` and `b.CriticalOrbits W z`, and give the
gain with the phase-zero modulus. I kept the existing interface. Activity
still matters when using these inequalities to infer positive shear.
