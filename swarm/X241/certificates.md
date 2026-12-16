# X241 · Certificate handoff for statement 25

The [results](result.md) and [eight axiom lines](verification.txt) refer to `bff4d6b`. All six reductions on the existing N row passed. The nine open lemmas below require additional disk rows. Their current Lean types are the contracts. Each is used already. A is shared between the two remaining targets. The small calculations and shortcuts below guide a certificate writer and still need formal verification where indicated.

## Common inputs and guards

Use the namespace `QS.ClockCurve.Curve` and the [curve at one Taylor center](../../lean-pressure/QS/Lib/ClockCurveExclusionCurve.lean#L28). Its `rows` field has type `Pressure.TaylorRowsThrough d s 4`. By [definition](../../lean-pressure/QS/Defs/PressureClock.lean#L25) this includes Riccati and **all ten** equations through level six. For degree m from 2 through 5, `u.rows.2 m hm h5` gives Qₘ and all Cₘᵢ with 2 ≤ i < m. No extra row hypothesis is required.

* Keep the arclength derivative D. Set K = k², P = Dk/k, x = −nσ, p = P+x, T = τ−I₂, Y = T+n/K. Use `u.nk`, `u.nn`, `u.nz`, `u.pn`, `u.Yn`, `u.Dx` and `u.Dz`. The real profiles remain constants, even at a complex end. The residues need not be real.
* At `w : EndPlace u`, ord z < 0 and ord k < 0. Write r = `w.index u.k` = ord k / ord z > 0. For `Signed w s` we have s = ±1, x → −ins, P → inr. X152 uses J = is and signed speed R = sr. The growing sine is −i times the growing cosine for both s. A leading cosine of order kᵈ at index j can be nonzero only if dr = j. Use `w.phase_exact`, `w.normalized_mode`, `w.matched_value`, `w.return_mode` and `w.forbidden`.
* [Pair and Stationary](../../lean-pressure/QS/Lib/ClockEndBalanceRatesOrigin.lean#L22) use cosine limits in units in, in² and in³. The first is divided by K, the second by K for bounded spin and Kk for divergent spin. The two third cosines have divisor k⁴. [Fast](../../lean-pressure/QS/Lib/ClockEndBalanceFast.lean#L23) includes t ≠ 0 and the leading balance equations.
* `ActiveClock.pilot_of_active u.hc u.hs le_rfl u.active` supplies zero j₂, j₄ and b₀₃. [InputIdentification](../../lean-pressure/QS/Lib/PressureInputIdentification.lean) covers the four raw jets with scales 3 Q₂, 24 C₃₂, 12 Q₃ and 360 C₄₃. [Curve.fourth_input](../../lean-pressure/QS/Lib/ClockCurveExclusionFourth.lean#L21) illustrates how to transfer a new identity to Taylor series. It uses corrected torsion for a rates identity on the interval. Do not assume pointwise Riccati on the whole interval from a Taylor identity. `Curve.four_rows` yields Q₂ and the reduced C, M, N.
* For the newest pairs, `QS.PressureRows.proof.2 u.d u.J u.hr` supplies [HasIncrementsOn](../../lean-pressure/QS/Defs/PressureRows.lean#L48). Its cubic and quartic formulas hold throughout the open set, so apply Taylor congruence at the center. For Cₘᵢ with i ≥ 2, [column_trial](../../lean-pressure/QS/Proofs/DiskRowsPivot.lean#L53) removes the last free displacement. With F = beforeFree d m (shape d (m−1)), [cf_column](../../lean-pressure/QS/Proofs/DiskRowsOrder.lean#L170) gives

  (m+1) Cₘᵢ = (m−i) [u^(m−i) v^i] Pv(d,F) − (i+1) [u^(m−1−i) v^(i+1)] Pu(d,F).

  For example, 5 C₄₂ uses twice the (2,2) entry of Pv minus three times the (1,3) entry of Pu. See [five_C43](../../lean-pressure/QS/Lib/PressureQuarticU.lean#L156) for the adjacent column. Qₘ uses column zero and keeps the last solve.

## A and B · Leading third and first matches

Both statements are in [ClockEndBalanceStationaryEnd](../../lean-pressure/QS/Lib/ClockEndBalanceStationaryEnd.lean#L55).

**First test.** At positive quarter speed, bounded spin, compute the adjusted C₄₂ coefficient in units of n³. After the lower pivots the expected value is (8l−9)/40, with cos₃₁/k⁴ → in³l. The N relation in `Stationary.second_eq` gives 27−72l = 0 here. The projected difference below would give −2l = 0. This test catches both the polarization sign and subtraction of the leading weight. Compare [X152 B1, stationary values](../X152/fourier.md#stationary-values) and [infinity.py](../X152/infinity.py).

**A. `Rates.third_projection_raw`.** The hypotheses give r = 1/4 on either sign or r = 3/4 with s = −1. They include either bounded Y or a nonzero limit of Y/k with the first pair absent, a zero first cosine residue at scale K, an absent second pair, and cos₃₁/k⁴, cos₃₃/k⁴ → in³(l,m). The first pair may be present below its leading scale in the bounded case. Prove

    (1−3s)l + 9(s−1)m = 0.

For the projected rows in [X152 C §5](../X152/spin.md#5-one-lower-weight-at-the-slow-poles) and [edge.py](../X152/edge.py), the lower remainders in C₄₂,C₄₃ are D₀, −isD₀/3. Their combination C₄₂ − 3is C₄₃ cancels D₀. The cubic increments are (b₃−9d₃)/5 and (−a₃+3c₃)/5. Polarization therefore leaves n³/5 times the stated expression. The outstanding calculation establishes the cancellation on the actual rows, including the differential subtractions before taking a lower weight. In the source the divisions by the formal spin pivot are exact polynomial divisions. There is no assumption that its evaluated value is nonzero. The consumers are `Stationary.third_entries` and [Fast.direct_raw](../../lean-pressure/QS/Lib/ClockEndBalanceEdge.lean#L65).

**B. `Rates.Stationary.negative_half_raw`.** At s = −1 and r = 1/2, use the bounded chart with the first cosine divided by K tending to in a. In the B1 table F = −a, so C₄₂/n³ after elimination gives (7a−36)/10. Check this without assuming that a is nonzero. `Stationary.negative_pilots` combines it with 37a = 36 from `reverse_eq`. The reverse combination already excludes negative unit speed. No stationary Q₄ certificate is needed.

## D1–D3 · Divergent integer tests

See [ClockEndBalanceDivergent](../../lean-pressure/QS/Lib/ClockEndBalanceDivergent.lean#L30), [X152 I §3](../X152/poles.md#3-first-integer-orders-for-divergent-spin), [slowjet.py](../X152/slowjet.py), [initial values](../X152/refine.txt) and [pivots](../X152/slowjet.txt). All three feed `Rates.Fast.classify`. Set H = 1/k. Scale each degree-m row by H^(2m−2). The target is the H³ coefficient of H⁶ C₄₂ after the indicated pivots. These source values are checks to derive, including the profiles.

| Lemma under `Rates.Fast` | r, t² | Δ, C₀ | Nonzero matching cosine | Final C₄₂ coefficient |
|---|---|---|---|---|
| D1 `third_raw` | 3/4, −11/8 | 5/2, 277/32 | cos₃₃/k⁴ → 5in³/96 | 93tn²/320 |
| D2 `second_integer` | 2/3, −1/6 | 1/9, 83/648 | cos₂₂/k³ → 5in²t/18 | 31tn²/162 |
| D3 `seven_raw` | 7/16, 1/32 | 5/128, 1849/16384 | none | 10395tn²/16384 |

**First test.** D3 has no matching oscillator. Check the first Q₂ pivot −123n²/64 in the source normalization, then the order-two C₃₂ pivot −5n²/192. Keep all powers of n and t until the last row. The three obstructions are nonzero since n and t are nonzero.

* All have s = 1. `Fast.leading_profile` gives Δ+iB once a = 0. Derive C₀−iC₂₁ from the lower cubic row and apply `Curve.real_signature`. The scripts use B = C₂₁ = 0 after that reality argument.
* D1 and D3 have both lower pairs absent by `Indicial.Branch.absent`. D2 has the first absent by `Indicial.Matched.absent`. Its second limit follows from 3b = t(t²+1), and the second cosine has `J.Good`. In D1 use `h.coupled.result` with `Coupled.verified` and `positive_waves`. The index-one third limit l vanishes by `ml`, and `Coupled.unmatched` reduces `eq` to −45/4 + 216m = 0. This gives m = 5/96. These substitutions describe the route inside the open lemmas.
* For cos₃₁/k⁴ the growing H exponents in the three cases are 8/3, 5/2 and 12/7. Each exceeds 3/2, so the growing part y satisfies `J.Good` with both initial coefficients zero. To discard later integer coefficients, project Dy = (in−4P)y. Once all earlier integer coefficients vanish, order j gives ((4−j)P₀−in)yⱼ = 0. No j from 0 to 3 has (4−j)r = 1 here. The opposite term has order above four. For r < 3/4, the index-three pair is absent by `w.forbidden` from the regularity of the third cosine divided by k⁴ supplied by `Coupled.Result.three`.
* In source units the Riccati pivot is n(jr−2). At D2 and j = 3 the zero pivot imposes a constraint. Keep the third tilt coefficient free and use the constraint to solve the second spin correction. No negative integer case is requested. `Coupled.Data.opposite` already excludes it.

## C1–C4 · Bounded integer tests

See [ClockEndBalanceBounded](../../lean-pressure/QS/Lib/ClockEndBalanceBounded.lean#L68), [X152 I §4](../X152/poles.md#4-bounded-spin-level-six), [bounded.py](../X152/bounded.py) and [pivots](../X152/bounded.txt). Set h = 1/K and scale degree-m rows by hᵐ. Here t is the unscaled limit of Y, equal to n t₀ in the source. All have s = 1 and a supplied `Signature`. The first pair is absent. Use the quartic increment with (a,b) the cosine and sine of (4,2) and (c,e) those of (4,4). The following direct terms can be separated before calculating the lower rows.

| Lemma under `Rates.Stationary` | Input and coefficient to prove | Consumer |
|---|---|---|
| C1 `half_four_raw` | r = 1/2, `NoEarly`, cos₄₄/k⁸ → v. The h term of h⁵ C₅₄ gives −2iv/3 = 0. | `half_quartics` excludes (4,4). |
| C2 `half_two_raw` | Same speed, (4,4) absent, cos₄₂/k⁴ → in³v. At h³ let d = 12tn + 8nI₂ + 1. Q₅ gives v = d/15 + 1/12 and C₅₂ gives n³d/12 = 0. | `half_quartics` forces (4,2). |
| C3 `three_quarters_raw` | r = 3/4, cos₃₃/k⁴ → in³/72, second pair absent. The h³ combination 2 C₅₂ − 3i C₅₃ after scaling gives 5n³/96 = 0. | `classify` rules out this speed. |
| C4 `full_four_raw` | r = 1, t = 0, (3,3) absent. Allow the second harmonic. For cos₄₄/k⁴ → in³v the h³ Q₅ solve gives v = 0. | `full_quartic` excludes (4,4). |

**First test.** In C1 the direct increment is (−b+2e)/3. Dividing by k⁸ keeps only e with residue −iv. Check vanishing of the contribution of the data with degree four removed at this weight. No full order-three lift is needed for C1.

**Simplifications for the remaining checks.** The quartic Q₅ increment is (4p(a+4c)+8n(b+5e))/3. The direct pivots in C2 and C4 are 10n⁴/3 and 40n⁴/3 respectively since p tends to −in/2 and 0. In C3 the exact combination of increments is

    2 δC₅₂ − 3i δC₅₃ = 2i a − 8(e+i c).

The last parenthesis is regular by `w.return_mode`. The term h⁵a has order at least 5−2/(2r) = 11/3 in h. Thus the whole direct increment is strictly above h³. This cancels the growing index-four mode before projection, leaving the rows with degree four removed. This calculation is a proposed shortcut for C3, with no change to the goal. The lower terms still require a certificate.

In source units the Riccati pivot is 2n(jr−1). Keep the free second tilt correction at r = 1/2 and the free first tilt correction at r = 1. At half speed keep the (3,1) input with arbitrary limit of h cos₃₁. At unit speed the second cosine divided by K has `J.Good` by `Calm.Precision.wave`.

## Projection and verification

[IntegerJet](../../lean-pressure/QS/Lib/ClockEndBalanceInteger.lean) uses a projection L at scale one, P₀ = inr and coefficient L(P x k^(mj))/P₀ at order j in k⁻ᵐ. With m = 1, d = 3 for divergent spin or m = 2, d = 2 for bounded spin, `J.Good` requires a constant and a linear term with remainder strictly above power d/2. [product and coeff_D](../../lean-pressure/QS/Lib/ClockEndBalanceIntegerProduct.lean) and [Ready.jets and Ready.riccati](../../lean-pressure/QS/Lib/ClockEndBalanceIntegerLift.lean) apply through d. For divergent spin HT = Y/k − nH³. For bounded spin T = Y − nh. Track these shifts when comparing the scripts with the Lean variables.

In the bounded case, prove the order-zero cancellation for the raw scaled rows with free axial jets as in `bounded.py:precision` before using the extra h to work through d = 2. `J.Ready` alone supplies no generic product rule through h³. For both charts check the nonnegative weights of the actual scaled rows and the effects of nonmatching modes. The [IntegerPhase](drafts/ClockEndBalanceIntegerPhase.lean.txt) and [IntegerWaves](drafts/ClockEndBalanceIntegerWaves.lean.txt) drafts give a possible precision argument for matched modes. The latter has no completed build. Both are outside the audited package.

Keep the mathematical applications short. For new large calculations use a named identity in Proofs, generated data in QS/Data and a reproducible script in gen with its command and hashes recorded. Keep the dependency direction acyclic by importing the certificate inputs below the module containing the application. Check the simplest direct identity first on the cluster if large. Include a targeted cached build of the affected root and its axiom lines. The pressure guide at `904e7e4` governs this workflow.
