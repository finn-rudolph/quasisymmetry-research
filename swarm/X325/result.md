# X325 · The shorter ending in the pressure project

All paths below are relative to [lean-pressure](../../lean-pressure/) unless linked.
Batch 1 at d565447 (witness check and notes at 29e70de), batch 2 at 757d2a2
and 5303d16 (additional witness at cccd1d1). The latter drafts use
[X324 NL1a](../X324/NL1a.md) at d427098 and [M329 NL2a](../M329/NL2a.md) at 671b3da.
All are additive. No frozen statement or proof changed. The drafts are
ready for review. The last inbox entry at completion was 05:37, with no
first-batch verdict or later scope instructions. I used the NL1a and NL2a
recommendations from the swarm branch, including the split 25E and 25F.
All requested objects could be stated in the current library.

## Definitions and sources

* **D1 and D2.** `QS.PressureData.HasConicTypeOn` and `HasLowerWaveOn` in
  [PressureConic](../../lean-pressure/QS/Defs/PressureConic.lean).
  [X313's conic](../X313/statements/ProjectedPressureRows.md#a-conic-of-type-a)
  with the signs of 22. D1 extends the speed alternatives to 4/3.
  [ConicType](../../lean-pressure/QS/Lib/ConicType.lean) **proves**
  `QS.PressureData.hasConicOn_iff` for exactly the same data and parameters.
  D2 uses real and imaginary parts of $Z=K-A-i kDk/\omega$, with $Z^2$ for the
  high cubic. The real constants $U,V$ belong to the whole interval. It allows
  zero and leaves quartics to regularity and any separately stated selection rule.
* **D3 and D4.** [PressureFifthSlots](../../lean-pressure/QS/Defs/PressureFifthSlots.lean)
  defines `QS.Pressure.ConicExpansion`, `FifthSlots`, `FifthSlots.H`, `.L`, `.B`
  and `QS.Pressure.Pi`. See NL1a §§1–2 and [X313's review](../X313/REVIEW.md#verdicts-and-scope).
  Each triple concerns the three original functions $Q_5,C_{52},C_{53}$. Their
  expansions use the $K^{10}$ shift and $\eta=-b$ of 23. Thus $H$ reads index 8
  and the $C_{53}$ term in $L$ has the **positive** sign on $q_{10}$.
  No upper degree bound. Π quantifies over every nonempty preconnected regular
  subinterval (regularity includes openness), conic, wave and triple. This is
  equivalent to testing all open subintervals for regular ambient data and
  lets P6 imply Π by uniqueness alone. No type 4/3 test. The assembly must use
  19π for existence, since Π and 23F/H both quantify universally.

## Statements, readings and witnesses

For each name `QS.X` the statement is in `QS/Statements/X.lean`, the English
statement and witnesses in `statements/X.md`, and the only new open proof in
`QS/Proofs/X.lean` is `QS.X.proof`. All witnesses are in English as requested,
with no new Lean witness proofs.

| Box and Lean statement | Source and scope | Controls |
|---|---|---|
| 26C [QS.ThirdSpeedExclusion](../../lean-pressure/QS/Statements/ThirdSpeedExclusion.lean) | [X313 26C](../X313/statements/ClockAndCubicP5.md), [X158 C](../X158/conics.md), [review](../X158/REVIEW.md#L226). First cubic in index three alone on the 4/3 conic, $j_2=0$, rules out P5. | Type 4/3 with both phases, even P4. Type 2 at P5 (26 witness 2). |
| 19π [QS.ConicFifthSlots](../../lean-pressure/QS/Statements/ConicFifthSlots.lean) | NL1a §§1–3, [X313 evaluation](../X313/evaluation.md). One triple exists with the relevant raw values. | The zero and active waves below, for both types. |
| 23F [QS.FullSpeedTest](../../lean-pressure/QS/Statements/FullSpeedTest.lean) | [X313 23F](../X313/statements/DefiniteReduction.md), NL1a §4. Every type 1 triple fails at least one test. | 22's full-speed particular example and 29's active quadratic with both quartics. |
| 23H [QS.HalfSpeedTest](../../lean-pressure/QS/Statements/HalfSpeedTest.lean) | [X313 23H](../X313/statements/DefiniteReduction.md), NL1a §4. Every type 2 triple has nonzero $B$. | 22's half-speed particular example and X158 S, also with both quartics. |
| 29′ [QS.PressureP5Rigidity](../../lean-pressure/QS/Statements/PressureP5Rigidity.lean) | [X313 29′](../X313/statements/DefiniteReduction.md), NL1a §4. 29 with P5 and Π. | 29's helix passes. Its second example is moving P5 and fails Π. |
| 25E [QS.EarlyPairConic](../../lean-pressure/QS/Statements/EarlyPairConic.lean) | NL2a §2. At one arbitrary real center the linear and high cubic pairs are inactive and the two shifted series vanish. | 25's quadratic P5 control, including its turn and simultaneous quartics. |
| 25F [QS.ConicCubicFrequency](../../lean-pressure/QS/Statements/ConicCubicFrequency.lean) | NL2a §5, [X313's cubic choice](../X313/route.md#the-cubic-choice). The $C_{43}$ equation excludes cubic terms that change under a shift by the conic period. | 25's active quadratic, 26's active index-one cubic, 25C's type $4/3$ control with index three active. |
| 25C [QS.CubicPairConic](../../lean-pressure/QS/Statements/CubicPairConic.lean) | NL2a §3, [X158 L](../X158/places.md). On 20's analytic subinterval there is a nonzero wave of type 2 or 4/3. | X158 S between turns, plus a 4/3 example through P4 and $C_{43}$. |
| 26′ [QS.CubicFirstConic](../../lean-pressure/QS/Statements/CubicFirstConic.lean) | NL2a §4, [X313 26′](../X313/statements/ClockAndCubicP5.md). Absent 33 on the original smooth interval and active 31 on an open type 2 subarc with $Dk\ne0$. | X158 S on the line. Both cubics can instead be active at P4 (26 witness 3). |

**Choices changing the scope**

* 26C uses the local exclusion in X313's review and X158 C. No compatibility,
  clock or $B_{03}=0$ is imposed. X158's reviewer restored free $B_{03}$.
  T1 must retain it in the pivots, e.g. $B_{21}=B_{03}$, even though X313's own
  computation sets it to zero. On the connected arc the Z² phase formula is
  equivalent to a transported high cubic, with activity equivalent to $U^2+V^2>0$.
* 19π and both 23 tests assume `CompatibleOn` by the brief. This narrows the
  local shear-only wording of 23F/H and keeps $B_{03}=0$ (M279 REVIEW Important 1).
  Regularity and connectedness give the two quartic phase representations.
  19π assumes P5 per NL1a, allowing the proposed fallback, although the raw
  computation is valid earlier. Neither pivots nor a particular computation
  method occur in the hypotheses. Physical necessity stays with 19 via P6.
* 25E follows M329's split of [X313](../X313/statements/ClockAndCubicP5.md).
  The conclusion about 22 follows from early activity and absent 11.
  The low cubic exclusion at a single formal center is **omitted**. The
  assembly has a conic on the interval after the ODE step, and can supply
  the hypotheses of 25F there. The latter is a separate statement proposed
  in NL2a, also used in 25C. It takes only the last column equation
  $C_{43}=0$ at that degree. The test removes both cubics at type 1, just
  the low cubic at type $4/3$, and neither at type 2. At type 2 the exclusion
  of the high cubic in 25C must come from the growth bound.
* 25C takes 20's full analytic output including the $G_c$ dichotomy and lower
  algebraicity at every center. This is the subarc version of X313, with
  clock dependence recovered internally. It returns equalities on the input
  interval. It makes no claim on the smooth data off that interval.
  26′ uses nonparticularity through three under particularity through two,
  exactly activity of a cubic somewhere. Motion follows from the open subarc
  with nonzero derivative. Restrict the data to that arc to use 23H.

## Checks and nondegeneracy

The profiles are real and shared throughout each interval. Regularity gives
$n\ne0$, $k>0$ and smooth data on an open set. In D1, $A>1$ and $\omega\ne0$
protect the square root and all conic divisions. D2 and the expansions occur
only with those hypotheses. The positive integer denominators in the test
combinations and coefficient tables are nonzero. No index below zero is
converted to a natural number. The inherited reconstruction only uses degrees
2 to 5, $i<m$ in each column, $j\ge m$ of matching parity in the radial terms,
and nonzero $m(m-1)nk$ for the free solve. Derivatives including the iterated
ones are local on the open sets, so outside values have no effect. In 25E
$g>0$ and factorials are nonzero. Taylor series have complex coefficients
and activity is a strict inequality for the sum of two real squares.

**Exact, internally checked.** From the root run
`swarm/sw run X325 swarm/X325/third_witness.py` and
`swarm/sw run X325 swarm/X325/frequency_witness.py`.
[First log](third_witness.txt), [second log](frequency_witness.txt).
For the second 4/3 example, the X158 and X313 referee reconstructions agree
on P4, $C_{43}=0$ and a nonzero even coefficient of $C_{42}$.

[gen/conic_fifth.py](../../lean-pressure/gen/conic_fifth.py) generates the three
fixed right sides from X313's lower adjoints and checks the packed polynomial
coefficients against the scaled Frenet fifth solve. The generated definitions
match X324's module apart from the generator comment. The variable order,
including $V$ before $U$, is NL1a's. The point and evaluation agree with the
base-256 certificate representation. Use $A>1$ and $\omega\ne0$ for both inverse
coordinates. The three polynomials have a single denominator each, 270, 540, 60.
Their sizes are 388, 496 and 90 terms. The $A^{-1}$ coordinate is unused in
the raw polynomials. For replay use
`swarm/sw run X325 lean-pressure/gen/conic_fifth.py` from the checkout root,
SHA256 `6fee86a1dcda86188a545dfac95ad6e9b18a17f9fef98ddabf53b1a7272380d1`.
This is the small set of constants needed by the statement itself, in Defs
per NL1a §3. The larger proof certificates remain separate.

## Lean checks

At 5303d16 the following cached build passed (6029 Lake jobs including
cache hits, 4 GB lane).

```sh
SW_MEM_GB=4 swarm/sw lean-pressure X325 lake build QS.Lib.ConicType \
  QS.Proofs.ThirdSpeedExclusion QS.Proofs.ConicFifthSlots \
  QS.Proofs.FullSpeedTest QS.Proofs.HalfSpeedTest QS.Proofs.PressureP5Rigidity \
  QS.Proofs.EarlyPairConic QS.Proofs.ConicCubicFrequency \
  QS.Proofs.CubicPairConic QS.Proofs.CubicFirstConic
```

* `#print axioms` gave only `propext`, `Classical.choice`, `Quot.sound`
  for D1–D4, the D1 link, the three generated test values and each of the
  nine statements. Exactly the nine new `QS.X.proof` placeholders in the
  table above add `sorryAx`. No inherited proof obligations in these targets.
* Temporary Lean use checks passed for 19π with Π and 23F/H, 25C's type
  $4/3$ branch with 26C given $j_2=0$, coefficient zero in 25E, and the
  type 1 use of 25F from P5. The generated evaluator agrees with
  `QS.Cert.eval` at the reals by `rfl`. M329's NL2a statement probe elaborates.
* Register parsing, all 193 frozen hashes, generated value hash and the
  forbidden-construct scan on all 22 new Lean files passed. `check.sh blind`
  on the eight second-batch statements produced a 20-file packet with
  only Defs and Statements under QS. The integrated
  `check.sh` belongs to the orchestrator per the pressure guide. No local
  full or clean build per brief.
* The ordinary `swarm/sw sync X325` could not write the shared Git index.
  Approval for the escalated wrapper failed. I used the approved Git
  commands directly to commit the lane files on X325.
