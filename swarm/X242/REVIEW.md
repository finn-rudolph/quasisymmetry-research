# X242 proof review · Mixed ordinary poles in pressure 25

**ACCEPTED for the Lean reductions and the writer's exact mathematical evidence. The four finite contradictions remain open in Lean.** I found no mathematical GAP, lost sign, omitted exceptional value or frozen change. For the next lanes I recommend [one projection per profile](#one-projection-per-profile), which also covers a zero first oscillator. It removes both exceptional-case calculations and the power 42.

Reviewed `3d76458bec43d1f9b7578a93d4cf66bdb55bf953` against `ec23acb90`. The Lean tree agrees with the writer's build at `c372789`. [BranchExpand](../../lean-pressure/QS/Lib/ClockCurveBranchExpand.lean) agrees with X243 at `4e5c76f`. The changes concern the proof of [25](../../lean-pressure/QS/Statements/ClockCurveExclusion.lean), an alternative argument for the mixed cases of [aaa773f7](../../knowledge/graph/aaa773f7.md). No change to that graph statement follows.

## Lean scope and open obligations

[Cached build excerpt](review/build.txt) and [selected axioms and dependency trace](review/roots.txt) are from these commands at the requested revision, on cores 2–3 in the 5120 MiB scope. The second uses `#print axioms` and the checker's `qsCheckSorries` on selected roots only.

```sh
SW_MEM_GB=5 swarm/sw lean-pressure X242 lake build QS.Proofs.ClockCurveExclusion
SW_MEM_GB=5 swarm/sw lean-pressure X242 lake env lean --stdin < swarm/X242/review/roots.in
```

Both passed. ORCH retains the combined audit before merge. I ran no package audit or comparator.

The graph evidence applies to the lift under its stated hypotheses only.

`Lean: QS.ClockCurve.Curve.Mixed.Root.test, commit 3d76458bec43d1f9b7578a93d4cf66bdb55bf953, targeted check passed`

* Only `propext`, `Classical.choice` and `Quot.sound` appear for `Branch.expand`, `FullAt.expand`, `FullAt.integral`, `FullAt.nonresonant`, `Mixed.Root.det_ne`, `Mixed.Root.lift`, `Mixed.Root.test`, `Mixed.valid` and `Mixed.Transform.check` in `QS.ClockCurve.Curve`. Direct signed expansion from `FullAt` removes the previous pole-classification dependencies from these uses. Those classifications remain open elsewhere.
* [Common.mixed_test](../../lean-pressure/QS/Proofs/ClockCurveExclusionMixed.lean#L44) reaches exactly [ordinary_partner](../../lean-pressure/QS/Proofs/ClockCurveExclusionLocal.lean#L173), inherited. `Full` follows from `Common` and the second oscillator supplies activity. The caller uses \(B=c_{21}=0\) and the fast/linear profile disjunction. Disjoint quadratics select the right \(d_0\). The Laurent identity is already a hypothesis. Producing it in `Full.regular` still needs ordinary regularity, including the cancellation in `AtPole`.
* Each unchanged target below reaches **exactly** `ordinary_partner` and its listed [new whole-body sorry](../../lean-pressure/QS/Lib/ClockMixedPoleProjection.lean#L23). These, `Common.mixed_test`, the four consumers, `Full.regular` and `QS.ClockCurveExclusion.proof` all show `sorryAx`.

| Consumer | New obligation under `Mixed` | Profile | First oscillator |
|---|---|---|---|
| `fast_mixed` | `certificate_fast_absent` | fast | \(A=0\) |
| `linear_mixed` | `certificate_linear_absent` | linear | \(A=0\) |
| `fast_first` | `certificate_fast_present` | fast | \(A\ne0\) |
| `linear_first` | `certificate_linear_present` | linear | \(A\ne0\) |

All four are exact, strictly smaller obligations. They assert impossibility of [Scaled.Check](../../lean-pressure/QS/Lib/ClockMixedPoleOrder.lean#L83) through six over \(\mathbb C\), with just the indicated extra conditions. Fast uses \(1228g^2-172g-3=0,\ d_0=12\Delta+7,\ (a,b)=(-1/2,1)\). Linear uses \(8497225g^2+14984849g+5666416=0,\ d_0=8+400/583,\ (a,b)=(20/583,0)\). Here \(\Delta=-1/2-3g\). No place, rationality, unramifiedness or pole count occurs in the tests.

`Full.regular` reaches ten open lemmas, the four new ones plus `ordinary_partner`, `ordinary_table`, `finite_zero`, `finite_unit`, `first_zero` and `first_unit`. The root of 25 reaches 22 in all, enumerated in [the trace](review/roots.txt). The other twelve are inherited and outside this review. A passing build here gives no completion claim for 25.

## From the actual rows to the eight equations

The substantive saving over [L](../X152/mixed.md) and [N](../X152/ordinaryfirst.md) is that one logarithmic end and both tails of the given Laurent \(H\) suffice. The lift keeps the integer polynomial background and kills a first fractional remainder by the indicial determinant at any rational order. It may choose the sign of \(t\) locally. `Root.test` at 5 gives the jet through 6. The ordinary sine sign, one versus two ordinary poles and the extra \(K(Y-Y_0)\) identity never enter. Neither quartic row is needed **for these four implications**.

I reconstructed the equations in [direct.py](review/direct.py) from `Scaled.Check`, [JetData](../../lean-pressure/QS/Lib/ClockMixedPoleChart.lean), [row](../../lean-pressure/QS/Lib/ClockMixedPolePacked.lean) and [weight](../../lean-pressure/QS/Lib/ClockCurveExclusionJetCore.lean#L43). It reads the actual `jet_Q2_0`, `jet_C_0` and `jet_M_0` lists, following their chunk references, and imports the writer's formulas only for the final comparison. All 48, 269 and 881 terms were decoded as signed integers and 39 base-256 digits. Slots 23, 31–34 and 38 have zero exponents. Loss \(d-\deg\) is nonnegative and multiplies by that power of \(s\zeta\). Loss above six drops 0, 10 and 70 terms respectively.

The guards \(n\ne0,\ g\ne0,\ t^2=g\) make \(n/t\) nonzero. Modulo \(s^7\), \(\zeta=j.Z\) is therefore a unit. Every allowed jet gives \(U=n/(t\zeta), V=j.y\,U/t, X=j.x/(-in)\), with constant terms 1 and linear terms \(-D,2-2D,2\), where \(D=L\). The link forces \(j.P=in(1-sU'/U)\). Euler differentiation preserves the modulus. I used fifteen independent higher coefficients, iterating the actual \(D_{\rm flow}\) on \(p\) and \(D_{\rm flow}+j.P\) on \(y\).

For \(m=1,2,3\) let \(u=A,B,2gB/3\), respectively. Here \(B\) denotes `Scaled.B`, the second amplitude, whereas the earlier vanishing `Curve.B` is the profile slot \(b_{11}\). The two cosine pieces are \(iu\zeta^m/n\) times \(1,-E^ms^{2m}\). The sine uses \(u\zeta^m/n\) times \(1,+E^ms^{2m}\) where read. This retains the returning first and second phases and the third cosine through six. The free \((3,1)\) slot drops by its exponent. `Valid.zero_A` uses \(nr\ne0\). The independent variable \(E\) may even be zero in the finite tests. Powers of \(t\) pair to \(g\) after scaling, covering **both square roots**. The two profile quadratics have nonsquare discriminants, so exact identities and nonzero field pivots hold in **both embeddings**.

Dividing the packed rows by \(3\zeta^2,24\zeta^3/n,12\zeta^2\) gives the writer's \(Q,C,M\). Riccati has factor \(-n^2\). Dividing the Laurent relation by \(\zeta^2\) gives exactly the reflected constraints \(T_3=ET_1,\ T_4=E^2T_0,\ T_5=T_6=0\) of [shortcut.md](shortcut.md), with \(b/2\) on the shape term and the middle coefficient free. No reality or positivity condition was used in the elimination.

[The independent pivots and comparisons](review/direct.txt) verify that order-two Riccati leaves \(R=X_2\) free. Solve \(Q,C\) at two, \(M_2\) for \(I=nI_4\) with pivot \(-4\), Riccati/\(C,H\) at three and Riccati/\(Q,C\) through six thereafter. Every pivot is a unit of \(K=\mathbb Q[g]\) modulo the profile quadratic. Both charts give coefficient-for-coefficient equality on \(Q_3,M_3,M_4,H_4,M_5,H_5,M_6,H_6\) in \(D,W,E,F,R,C\), where \(W=nI_2,\ F=n^4,\ C=c_{12}\). No fast specialization of \(C\) was made.

## Refereeing the writer's determinants

I reran `checkrows.py`, `coefficients.py` and `determinants.py` using `SW_MEM_GB=5 SW_TIMEOUT=3500 swarm/sw run X242 swarm/X242/<script>`. All exited 0 in 1.9 s, 21.8 s and 422.1 s wall time respectively. Their outputs matched [rows](checkrows.txt), [absent](coefficients.txt) and [present](determinants.txt) byte for byte.

**Absent.** \(A,Q_3,M_3\) have successive nonzero constant pivots for \(D,R,F\). The six remaining rows have \(E\)-degree at most two, so their three-column matrix kills \((1,E,E^2)\). The twenty minors vanish. [matfast.py](../X152/matfast.py) uses shifted minors and their \(g\)-multiples in the \(1,g\) basis. The resulting 22 columns act on the two blocks \(C^j,gC^j\), \(0\le j\le10\). This avoids the invalid inference that two rational components vanish separately at complex \(W,C\). The sample rank only chooses rows. Integer determinants interpolated through the sum of row degree bounds have degrees 74 and 126 with constant rational gcd in each chart.

**Present.** The \(E\) pivot is \(2A/3\). Clearing its powers and subtracting multiples of \(M_3\) gives five quadratics and two cubics. There is no division by a possibly zero \(F\) coefficient of \(M_3\). The 22 by 20 matrix kills a monomial vector starting with 1. I checked the quadratic multiplication for \(G=cg,\ G^2=-ac-bG\) when the quadratic is \(a+bg+cg^2\), conjugate/norm division with exact remainders, Bareiss swaps and interpolation in \(D\) through the row bounds 136, 148, 138 with the extra evaluation at \(-1\). These compute polynomial identities, so a zero pivot at a candidate solution imposes no restriction.

| Profile | Prime | Image of \(g\) | Image of \(\alpha\) | Image of \(\beta\) |
|---|---:|---:|---:|---:|
| fast | 65519 | 30538 | 50038 | 42115 |
| linear | 65449 | 28575 | 40492 | 17286 |

Here \(\alpha\) solves \(A=0\), excluded in the present case. At \(\beta=(98-70610g)/3597\) or \((668749130-2433226290g)/2188184501\), respectively, I checked exactly that **only** the \(F^3\) column disappears. The two 19-row minors retain \(W\)-degrees 26 and 29 and reduce to coprime polynomials. The script's width assertion alone would not identify which column disappeared.

Elsewhere the three minors omit \((20,21),(0,1),(18,21)\) in zero-based numbering. Exact coefficient division by \((D-\alpha)^{42}(D-\beta)\) leaves total and \(W\) degrees \((37,25),(45,27),(37,24)\). Each top \(W\) coefficient vanishes at \(\beta\). At \(\alpha\) the first leading coefficient vanishes, and each partner has a double leading zero and a vanishing next coefficient. Thus both Sylvester determinants contain \((D-\alpha)^2(D-\beta)\). In the highest column a partner entry already gives the double zero. If the first polynomial supplies that column, the next column supplies at least one more zero since its next coefficient in the same row is unavailable.

For total degrees \(t,u\) and \(W\)-degrees \(w,z\), the Sylvester bound in \(D\) is \(tz+uw-wz\). Each determinant product takes \(z,w\) coefficients respectively with indices summing to \(wz\) after subtracting the row shifts. **Only the first resultant must attain its bound.** The reductions have degrees 1449 of 1449 and 1211 of 1213. Their monic gcd is exactly the cubic above. The first quotient therefore keeps degree 1446. The second degree 1211 is a residue-field measurement only.

The lift is sound. After integer row clearing, use the order generated by \(G\) with the required prime-to-\(p\) denominators inverted. The prime maps respect the quadratic. Monic divisions commute with reduction. If \(P,Q\) reduce to coprime polynomials and \(P\) keeps degree \(m\), then the Sylvester map with original degree bounds has zero kernel after reduction. Indeed \(UP+VQ=0\) implies \(\bar P\mid V\) with \(\deg V<m\), then \(V=U=0\). Its determinant is nonzero upstairs and stays nonzero under either embedding into \(\mathbb C\). A common complex zero would make evaluation annihilate the image. This proves exclusion even if the second degree falls. It requires the exact factors and bounds as well as the modular gcd.

[projection.py](review/projection.py) independently formed the matrices from my eight equations, interpolated numeric finite-field determinants in both variables and evaluated fixed-size Sylvester matrices directly. [The results](review/projection.txt) confirm both exceptional tests, both degrees and both gcds without calling the writer's resultant routine.

## One projection per profile

**New referee calculation, exact and internally checked, still to formalize.** [unified.py](review/unified.py) and [output](review/unified.txt) give a shorter certificate plan. Keep all eight equations. The following two changes suffice.

1. Put \(\tau=E-R/2\). In \(Q_3\) the coefficient of \(R\) after \(E=\tau+R/2\) is the original \(R\) coefficient plus \(A/3\). It is **constant and nonzero in \(K\)**, the same pivot as at \(A=0\) in [direct.txt](review/direct.txt). Solve for \(R\) for every \(D\). Before substituting, reduce each other row except \(M_3\) by \(d p-M_3 q\), where \(d=[RC]M_3\) and \(q\) is the monomial quotient of \(p\) by \(RC\). Repeat once more on \(M_6,H_6\). Here \(d\) is already a nonzero constant. Substitute \(R,E\) to get the same five quadratic and two cubic degrees in \(\tau,C,F\).
2. Suppose a matrix kills a vector beginning with 1 and a column other than the first is divisible by a polynomial \(b\). Divide that column polynomially and multiply the corresponding vector entry by \(b\). The matrix still kills the new vector **even where \(b=0\)**. Apply this twice.

Use rows \(M_3,M_4,H_4,M_5,H_5\) each times \(1,F,C,\tau\), then \(M_6,H_6\). The entire \(F^3\) column has factor \(D-\beta\). Move it onto the vector as above. Take these minors of the resulting matrix.

| Minor | Omitted rows | Interpolation bound in \(D\) before division | Total degree | \(W\)-degree |
|---|---|---:|---:|---:|
| \(f\) | 20, 21 | 84 | 37 | 25 |
| \(h\) | 2, 6 | 89 | 38 | 25 |
| \(k\) | 18, 21 | 85 | 36 | 24 |

All three leading \(W\) coefficients are exactly divisible by \(b=(D-\alpha)(D-\beta)\). In the shifted coefficient matrices for \(f,h\) and \(f,k\), the highest power column contains only leading coefficients or zeros. Move \(b\) from this column onto the last power of \(W\) in each vector. The resulting determinants must vanish at **every** solution, including \(\alpha,\beta\). Dividing an already specialized determinant equation by a possibly zero scalar would not justify this step.

Before moving \(b\), the Sylvester determinants modulo the listed primes have degrees 1250 and 1186 and monic gcd \(\bar b\). The first attains \(37\cdot25+38\cdot25-25^2=1250\). After moving the factor, degrees are 1248 and 1184 with gcd 1. The same degree argument proves the contradiction. The separate [finite-field matrix check](review/projection.txt) divides the columns **before** computing determinants and also tests the scaled Sylvester matrices at both exceptional values. This covers both values of the first-oscillator test with three bivariate minors per chart, no 22-row absent determinants, no 19-row exceptional determinants and no multiplicity-42 division.

## Recommended division of work

1. **Shared jet calculation.** Derive the eight equations from `Scaled.Check` once per profile, independently of \(A\). Start with \(Q_2,C_2,M_2\), including the exact powers of \(n,t\) and the pivot \(-4\). Preserve the four existing lemma signatures as wrappers.
2. **Polynomial matrices.** Prove the constant shifted pivot, degree reductions, the \(F^3\) column factor, three exact minor identities and their bounds and top factors. Test the fast \((20,21)\) minor first. Share the column lemma with the next lane.
3. **Sylvester and specialization.** In parallel prove the general degree and reduction lemmas, then certify the two finite-field determinant and gcd computations per chart. Keep the 1184 degree out of the characteristic-zero hypotheses. A separate local-proof lane can continue `ordinary_partner` independently.

The review scripts are evidence for the certificate writers. None supplies a Lean proof. Reproduction from the repository root took 3.7 s, 112.8 s and 23.9 s wall time respectively.

```sh
SW_MEM_GB=5 swarm/sw run X242 swarm/X242/review/direct.py
SW_MEM_GB=5 swarm/sw run X242 swarm/X242/review/unified.py
SW_MEM_GB=5 swarm/sw run X242 swarm/X242/review/projection.py
```
