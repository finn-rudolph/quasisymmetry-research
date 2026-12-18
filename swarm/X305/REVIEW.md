# Large tilt in 13 and 20 · X304, X305 and X306

**ACCEPTED for all four inputs.** I found no mathematical GAP, lost coefficient,
missing guard, new or inherited admission in these roots, or change or proposed
change to a frozen file. The four results fit X293 at `318428f`. The two
applications at that pin still have `sorryAx` pending integration.

## Fit to X293

| X293 obligation | Proof term at the reviewed revision |
|---|---|
| 13 · `QS.RankTransverse.V.PureX.prepared` | `QS.RankTransverse.V.Path.largeTiltReady h hx` at `ea09133` |
| 20 · `QS.ParticularAlg.Fast.Branch.LargeTilt.prepared` | `QS.ParticularAlg.Fast.Branch.largeTiltReady h hx` at `ea09133` |
| `QS.LargeTilt.Inputs.origin` | `QS.LargeTilt.classification` at `94cad0c` |
| `QS.LargeTilt.Inputs.endpoint` | `QS.LargeTilt.edgeClassification` at `769e0a9` |

I compared the statements in `TransverseLargeTiltEnd`, `AlgLargeTiltTest`
and `AlgLargeTiltInputs` with the four proof roots. Unfolding each `raw`
gives the indicated chart with the same binders. The shared Frame, Chart,
Zero and Edge modules match X293 byte for byte wherever used. The three
`LargeTiltSeries{Rows,Jet,Unique}` files match between X305 and X306.
Tracing project imports from the four roots, I found no differing
shared dependency against X293 and no import back through the consumers.

`Site.eqs` kills the cut and supplies the Euler laws for −2δ. At the
origin `Site.at_origin` supplies the product and zero constants. At the
second point `Site.angular` supplies the sign, center, dY = −12 and w₀ = 0.
Movement is used separately in X293. Neither classification needs it,
algebraic closure of the coefficient field or a surface dimension bound.
`QS.LargeTilt.exclude` uses the same prepared witnesses for the d = 0
argument and calls the second classification only for d ≠ 0.

## X304 · Both charts

* In 13 I traced `TransverseLargeTiltRowsInputs` and the solves through
  `Correct`, including `Flow.diff_Q`. The rows are 3Q, 3Qd, 24C and 12M.
  The chart uses K, α = DG/(2G), β = (p DT − T Dp)/G and S = Dβ.
  `Jet.Q` has no standalone KX correction and DX = X² + 2rT − r².
  The profile uses d = 2−e, 16h = 13d²−22d−48H₂₂+24 and pole multiplier
  4H₁₃−e j. The zero-profile constants are (I², j, 0) and the constant
  shift in DX is zero. X293 permits all three constants to vanish.
* In 20 `Conic20.orbit` and `Orbit20.identities` supply K = k²,
  L − 2α², fullB − 4α Dβ and the corrected fullM with DL, fullB and L
  substituted. Both charts multiply their pressure input by 32K/(24G)
  before scaling by c⁴. In 20 d = 2−4b₂₀+2b₀₂−pp and h has the X153 H
  normalization. The frequency unit pair gives the multiplier Π/n.
  Here the constants are (I₂², 3b₁₁, n b₁₁).
  Particularity at (1,1) and (2,2) kills slots 19–22. In 13 these slots
  are zero by definition.
* I checked the `1188c4f` fix and reran `ea09133:swarm/X304/diagnose.py`
  with matching inputs. The former 14 unsupported pressure terms all had
  coefficient zero. Substitution of `raw []` preserves every nonzero
  coefficient. All three full differences against X153 H vanish modulo
  the norm, with 25, 175 and 998 supported correction terms. In Lean
  `Match.clear` proves the substitution from the actual mode values.
* `Rows.Data.prepared` uses X ≠ 0, the curvature unit and the norm guard
  for K,G ≠ 0. The comparison checks the exponent budgets and carries,
  uses Kc² = y(u²+v²), and clears 24⁹. `Good` retains c or ℓy on
  the specified slots and the correct powers of the normal ideal in
  the tails. For the corrections t and k of `ZeroLaws`, the full pressure
  correction is 360t + 108k + d·y(4t + 12k). The last summand drops out
  at d = 0. With δ = cD, `Ambient.pole_mem` recovers w in the
  eight-generator ring from −12w,
  and `stable` restricts the derivation. Neither d nor the pole
  multiplier needs to be a unit. The pole law includes w = 0 and
  both conclusions give full `Prepared`.

## X305 · Origin and certificate

The [first-disagreement proof](../../lean-pressure/QS/Lib/LargeTiltSeriesUnique.lean)
gives angular determinant (n−4)(n−7). At n = 1 the u, y and w differences
vanish, so the pressure linearization −360(Δu+Δa)+30dΔy−12Δw kills Δa.
This leaves A = u₂, B = v₂, W = b₄, J = b₇, Y = y₄ and C = w₁₀.

`Form.val_residual` identifies the full 16R. `Jet.Fits.mul` uses the entire
antidiagonal through n. Euler differentiation preserves the index. The
[finite transfer](../../lean-pressure/QS/Lib/LargeTiltSeriesFinite.lean)
checks the center, free slots, first pressure coefficient and undivided
equations through 22 inclusive, including all resonances. Integer divisions
in the trial solver need no trust. The scale 9699690 is nonzero in
characteristic zero. `Verified.matches` precedes `Verified.vanish`, so
the pressure rows used for elimination hold for the given arc.

I independently decoded the generated integer coefficients into eight
exponents per monomial and recombined all nine identities with ordinary
exponent addition. All nine matched their positive integer multiples
exactly, without digit overflow. [Elim.apply_test](../../lean-pressure/QS/Lib/LargeTiltSeriesElim.lean)
uses `checkSum_sound`, restricts rows only at proved zero slots and
allows the extra norm row only with g = A²+B² = 0. The modular pivot
search and temporary eliminations of C and h impose no specialization
or division by Y²g on the proof.

The product gives CYg = 0 by taking a coefficient of a vanishing factor,
using u₁ = v₁ = 0 for the norm. BJ = WJ = 0. For Y = 0 the certificate
gives g⁶ = 0. Otherwise g ≠ 0 forces C = 0, then J = 0 gives g⁸ = 0,
while J ≠ 0 gives B = W = 0 and A¹⁰ = 0. Thus g = 0. For A ≠ 0,
B ≠ 0 forces J = 0, then A⁷Y² and A⁵(W+6AB) vanish. For A = 0 one
gets B = J = 0 and 144W²+(dY)² = 0. Factoring with the embedded ±i
works also at d = 0. `matchModel` sets w to zero on both sides only
after the pressure argument. The six other flow equations are independent of w.
H1 and H2 constrain the frame alone. The model denominators have
constant coefficient one. H2 includes the constant arc.

**Keep the single generated family.** I regenerated
[the file](../../lean-pressure/QS/Data/LargeTiltSeries.lean) in memory from
[the generator](../../lean-pressure/gen/large_tilt_series.py). All 526,411
bytes and the [registered digest](REGISTER.md) match. The mixed witness
alone has 483 terms. The shared pressure rows let Lean verify one
substitution and reuse it across the witnesses. Rows 13, 15, 17, 19 and
21 have no multiplier in any witness. They are redundant for elimination
but covered by the uniform through-22 check. I see no reason to introduce
a special index selection or split the family. Lean computes the jets
directly. Neither adjacent proof needs generated tables.

## X306 · Second equilibrium

`Endpoint.solve` gives rates 2 and 6 on u ± jv, radial roots −3,−4,
angular roots 0,3 and w rate 6. The center fixes the zero mode. The
anchors use (u+jv)₂/2, (−js)₃, (u−jv)₆ and w₆, preserving the lower
products in the individual sixth coefficients. With dY = −12 the y
series cannot vanish. Factoring the norm in the series domain gives
A = 0 or T = 0 or W = 0 under the pole law. `pair_spec` uses only
j² = −1 and dY = −12. Both signs survive. `Arc.vanish` transfers the
undivided jet checks through 10 and, once A = 0, through 18.

I reran `318428f:swarm/X293/edge.py` at those two cutoffs and compared
all eight normalized polynomials with `LargeTiltEndpointRows` (pilot
C = T, pressure factor 16). The third y coefficient vanishes, so the
shift in the pilot's angular slot does not change B. The combination
5R₁₀ + A(Y+14)R₈ cancels h with the required scale² on the eighth row.
I recomputed the following guards over the rationals using the rescaled
equations in `First.vanish`.

| Y | 505Y−6396 | determinant retaining T | determinant retaining W |
|---|---:|---:|---:|
| 16 | 1684 | 657211392 | −29652480 |
| −3/2 | −14307/2 | −24819493713840 | 522228863520 |

Thus A ≠ 0 fails for both profiles and both pole choices. With A = 0,
R₆ gives W = −32B² − (28Y−176)T/9. If BT ≠ 0 then Y = 2332/173
and the (T,B²) determinant from orders 12 and 15 is
−161953616495384064/5177717. If B = 0 and T ≠ 0 the order-18 cubic
modulo Y²+137Y−8 has the sole candidate −723240/7385355, which fails
the quadratic. This forces T = 0. The all-order angular comparison
retains w = −32(BX³)², including B = 0, exactly as `Edge` requires.

## Targeted evidence and remaining work

I checked `swarm:rounds/R24/JOBS.md` and the three corresponding logs
in `rounds/R24/cluster_out`. All completed with exit zero. The final
pressure sources match the local check revisions below. The cluster
targets and their dependencies are unchanged at the reviewed pins.

| Lane | Cluster result | Final cached build and axiom evidence |
|---|---|---|
| X304 | 33408596 at `1188c4f` built `QS.Proofs.AlgLargeTiltRows` and checked the 20 root and `TiltRows.verified` | `ea09133:swarm/X304/result.md` reports both roots, both tests and `Rows.Data.prepared` at `ec5f401`. The 13 evidence is the writer's local report. |
| X305 | 33411289 at `768625e` built `QS.Data.LargeTiltSeries`. Only `propext` in tests, flow, pressure and verified. | [checks.txt](checks.txt) records the check at `f0606a2` of the unconditional root and exact type. |
| X306 | 33407398 at `cd78af9` built `QS.Proofs.LargeTiltEndpointCheck`. Only `propext` in both direct tests. | `769e0a9:swarm/X306/verification.txt` records the check at `01df8d2` of the unconditional root, exact type, transfer, guards, recurrence, pole and model comparison. |

All four final roots report just `propext`, `Classical.choice` and
`Quot.sound`. I found no reason to repeat Lean builds. I ran no package
audit or comparator. X307 still has to connect these four terms and
X292's separate `Inputs.signed` for `LargeTilt.exclude` in 20 and
`Path.pure_x` in 13. I did not review the signed proof or the other
cases of `Path.no_other`. Keep one X305 register row and add its proposed
calculation index entry. ORCH checks the combined revision before merge.

At restart or compaction ORCH follows [AGENTS.md](../../AGENTS.md) and
[WORKING_MEM.md](../ORCH/WORKING_MEM.md), rereading the repository rules,
full Lean guide, pressure guide and current user decisions.

### Targeted Lean evidence

`Lean: QS.RankTransverse.V.Path.largeTiltReady, commit ea09133d9317335215ec4fd74cead027a7f3a843, check passed`

`Lean: QS.ParticularAlg.Fast.Branch.largeTiltReady, commit ea09133d9317335215ec4fd74cead027a7f3a843, check passed`

`Lean: QS.LargeTilt.classification, commit 94cad0c696a7dc6ae384d14d69e60f7043558449, check passed`

`Lean: QS.LargeTilt.edgeClassification, commit 769e0a9f377a3e60a1e7a4a66bd315efbf1d966c, check passed`
