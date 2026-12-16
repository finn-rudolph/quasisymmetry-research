# X245 · Statement 25, the two harmonic filters

**PAUSED at the cluster boundary.** The proof revision is
`28346e74fae940a2b2c2906b78e6266688bdc2a4`. No new admission.
The two former `sorry` proofs have been replaced by applications of
checked conditional theorems to named kernel comparisons. The unconditional
roots still require the comparisons below to build and pass the axiom check.
No mathematical GAP found. No change to a frozen statement proposed.

| Root in `QS.ClockCurve.Curve` | Locally checked | Pending kernel checks |
| --- | --- | --- |
| `Half.filter` | `Harmonic.half_end` and the application with the comparison hypotheses | X257's `checked_five` and `Harmonic.Half.checkC42`, `checkC43`, `checkQ4`, `checkC52` |
| `Matched.filter` | `Harmonic.matched_end` and the application with the comparison hypotheses | X257's `checked_five` and `Harmonic.Matched.checkC42`, `checkC43`, `checkQ4`, `checkC52`, `checkC54`, `checkQ5` |

The shared fifth-order comparison is inherited from X257.
All other pending comparisons are in X245's generated `QS/Data` modules.
Each is a direct closed `decide +kernel`. They compare the actual
substituted equations with the panels at the scales in
`ClockHarmonicFinish`. For Q₅ the scale is the positive denominator of
the represented table. The calculation fails closed on a missing table.

## Targeted checks and resumption

* X257 provided the C₄₂ and Q₄ caches. Lake confirmed freshness. Both
  `ClockHarmonic{Half,Matched}Low` and both `End` modules compiled locally.
  `SW_MEM_GB=5 swarm/sw lean-pressure X245 lake build QS.Lib.ClockHarmonicFinish`
  passed with the revised Q₅ input, including `ClockHarmonicEleven`.
* With `lake env lean --stdin` via the same wrapper,
  `#print axioms` on `Harmonic.half_end`, `Harmonic.matched_end`,
  `Harmonic.Fifth.gives`, `Harmonic.Fifth.rep`, `Harmonic.Fifth.more_ok`
  and the two temporary applications under those comparison hypotheses
  gave only propext, Classical.choice and Quot.sound. Both `checkunit`
  declarations use only propext. The unchanged norm hypotheses in the
  applications trigger unused-variable warnings.
* ORCH owns X245/four (33294626) and X245/five (33294629) on `e992fa0`.
  ORCH cancelled the obsolete Q₅ job (33294631). Its replacement (33298002)
  was submitted at `28346e7`. See [the requests and cache commands](NOTES.md).
  No local computation remains active. Leave X257's pinned sources intact
  until ORCH coordinates their update. The two data modules contain the
  input and elimination terms per ratio. Separate checks follow the pilot,
  quartic, pre-solve quintic, solved quintic and elimination arguments.
  No split for a file-size or local memory limit. See [register rows](REGISTER.md).
* A cache-only probe of `QS.Proofs.ClockCurveExclusionFilters` at 14:15
  returned exit 3. Lake listed exactly the six comparison dependencies
  in the first command below as needing a build.
* After installation of all matching caches, run the following. ORCH
  handles the combined audit. The workflow in `lean-pressure/README.md`
  supersedes the generic lane-wide check.

```sh
SW_MEM_GB=5 swarm/sw lean-pressure X245 lake build --no-build QS.Lib.ClockDiskInputFiveCompare QS.Data.ClockHarmonicHalfFour QS.Data.ClockHarmonicMatchedFour QS.Data.ClockHarmonicHalfFive QS.Data.ClockHarmonicMatchedFive QS.Data.ClockHarmonicMatchedLast
SW_MEM_GB=5 swarm/sw lean-pressure X245 lake build QS.Proofs.ClockCurveExclusionFilters
printf '%s\n' module 'import QS.Proofs.ClockCurveExclusionFilters' 'open QS.ClockCurve.Curve' '#print axioms Half.filter' '#print axioms Matched.filter' | SW_MEM_GB=5 swarm/sw lean-pressure X245 lake env lean --stdin
```

## Argument for statement 25

The common proof lives in `QS/Lib/ClockHarmonic*.lean`. The two entries
in `QS/Proofs/ClockCurveExclusionFilters.lean` retain the given hypotheses
and conclusions. Here A denotes `u.meanAt`, K denotes `u.K = k²`,
and S denotes `-u.x / c u.n`. Throughout, n is nonzero and A > 1.

1. `Harmonic.mirror` in `ClockHarmonicReflection` interchanges V and
   its formal conjugate as two transcendental inputs to the same rational
   function. Their product is A²−1. This fixes K and negates S. The two
   evaluations agree on constants, even complex constants. Hence a zero
   P(K)+S Q(K) forces both polynomials to vanish, since S ≠ 0 and
   DK ≠ 0 makes K transcendental. See `separate`. No second center and
   no interval of simultaneous vanishing of the frozen rows are needed.
2. `Harmonic.resolve` in `ClockHarmonicModes` uses the real and imaginary parts R,T of 2 amp/U.
   The corresponding cosine and sine are R(K−A)+T KS and T(K−A)−R KS.
   At half speed keep both components of (3,1). At matched speed first
   omit degree three from C₄₃. With (3,3) absent the omitted equation
   gives 72 cos₃₁ as a rational function of K,S. Both K and S are fixed
   by z ↦ −z because V = U z². The other side changes sign.
   Thus cos₃₁ = 0 and differentiation gives sin₃₁ = 0. See
   `Setup.pre`, `odd`, `Setup.complete`. Both (2,2) and (4,2) retain
   two components in the matched computation.
3. `Jets`, `Input`, `Rows` prove the substitutions in the actual pilot
   rows and X257 disk inputs. Half C₅₂ uses `base_five_columns.1` to
   remove the degree-four pair. Its entire correction is 4 sin₄₄, so
   the values of (4,2) need no restriction. `Fifth.rep` computes Q₅
   **after** the free fifth binormal coefficient has been solved. It
   extends the rates for slots 61–64. Slots 66,67 give the derivatives
   of slots 52,53. See `Eleven` and `Fifth.lift`. Smooth representatives on J
   are used for differentiation, then `Fifth.source` transfers at the
   Taylor center and uses the frozen Q₅ there.
4. `Projection` reduces S² to −1+2A/K−1/K², multiplies by K³² and
   checks the parity and bounds for every term. The row [d,j] is the
   coefficient at (32+d/2,j) in K,S. The packed variable n/2 is
   replaced by n with a checked factor 2³². `compare_ok` identifies the
   selected coefficients with the integer rows in `QS/Data`, allowing
   nonzero integer scales. `impossible` checks successive identities
   (nonzero integer times the target plus a sum of multiples of earlier
   equations is zero) with `RowLiftAlt.checkLaurent`. The only Laurent
   pairs are n,1/n and A,1/A. The last target is 1.

## Departures from X152 A §§4–5 and X211 review items 21–22

The integer equations already contradict one another after inverting n
and A. Consequently each requested scalar equality follows from False.
Neither proof uses the norm identity for U or the signature in the
corresponding case. The half proof also works without the presence of
(4,2). There is no need to divide by I₂, assert extra restrictions on
the profiles or reconstruct the two resultant gcds.

* Half leaves C₃₂[2,0], Q₃[0,0], C₄₃[2,1], C₅₂[4,0] after the
  triangular eliminations, including solving for both (3,1) components.
* Matched uses C₅₄[2,0] in place of C₅₃[2,1]. Together with C₅₂[2,0],
  C₅₂[0,0], C₅₄[0,0] and Q₅[2,0] this solves for g₅₀, I₆, the second
  component of (4,2), g₁₄ and g₃₂. The four final equations are
  A(A Q₄[−4,0]−2 Q₄[−2,0])/n, C₄₃[2,1], Q₅[−4,0], Q₅[0,0].
  This use of both Q₄ coefficients avoids a potentially vanishing pivot.

The generator uses the independent X152 recurrence for candidate
coefficients. In each case it finds the last identity by removing unit
monomials and using x=n²/A, u=A I₂/n, b=A². Modular pivots select a
square subsystem. An exact solve and a full polynomial check give 1
(half) or b³ (matched). Pullback, including A⁻⁶ in the latter case,
gives the unit in the original Laurent variables. Lean checks the pulled
back identities directly without relying on the search, a rank claim,
or any new change-of-variables lemma. `selection`, `Filter`, `solve`
and `finish` in the generator give all row indices and multipliers.

## Reproduction

From the repository root, `swarm/sw run X245 lean-pressure/gen/clock_harmonic.py`
regenerates all eleven `QS/Data/ClockHarmonic*.lean` files. Hashes are
in the draft rows at the end of `lean-pressure/STATEMENTS.md`.

The internal cross-check `SW_MEM_GB=5 swarm/sw run X245 swarm/X245/recheck.py`
has output SHA256
`c548d7291bbe701a925bca2fc12fe328fc202e4e99f5ac06585f4d3f9eca71dd`.
It reads the raw C₄₂,C₄₃,Q₄,C₅₂,C₅₄ polynomials, computes Q₅ using
the X257 arithmetic and compares each selected projection with the
X152 recurrence. The initial post-solve terminal failed a support
check in Python. The three "Missing rates" lines show the extra needs
of the solved shape beyond X257 and the oscillator rates. Only the
binormal component requires 52 and 53. Adding those two derivatives
gives 157515 Q₅ terms at scale 129600 in this calculation. All selected
coefficients matched, including Q₅. In Lean the denominator comes from
the terminal table directly. The Python check supplies no premise.

## Lane handoff

The sandbox gives `swarm/sw sync X245` a read-only Git index. Its
escalation request was rejected. I committed named files with the
approved Git commands, then ran sync after each commit and checked Git
status. For the orchestrator at session start or after compaction, follow
`swarm/ORCH/WORKING_MEM.md`, reread the repository rules and full Lean
guide including memory and generated data, and for pressure read
`lean-pressure/README.md` and the current user decisions. Carry this
instruction into each handoff.
