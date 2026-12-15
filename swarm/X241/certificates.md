# X241 to ORCH • separate certificate work

All names below are in QS.ClockCurve.Curve.Rates in lean-pressure.
The consumers already compose to the two assigned conclusions.
The precise equations for each request are the types in the named
modules. They are smaller than the general tables in the sources.

All start from Curve.rows (the transported Taylor rows through order
four) and the profile and phase assumptions of Curve. The current
packed consequences Curve.four_rows are Q2,C,M,N. The extra raw disk
rows below are absent from that interface. X241 reuses Q2,C,M,N for
the conceptual work. No changes to existing generators. For new
calculations please use the ORCH convention of a named lemma in Proofs,
data in QS/Data and scripts in gen.

## First test for a new lane

C42 at the stationary positive quarter speed is a useful first test.
Take the bounded chart with x = −in at the place, P = Dk/k of
residue in/4, spin Y regular and 1/k small. The first and second
polarized pairs are absent, only the index-one third pair can match.
The C42 coefficient after the Q2 and lower substitutions must give
8l = 9, with cos31/k⁴ of residue i n³ l. The N equation already
gives an incompatible value. See X152/fourier.md, Lemma B1,
“Stationary values”, and X152/infinity.py. Compare the exact raw
direct term to (8F−9)/40. This checks polarization, the elimination
before dropping one weight, and the relation to the existing packed
M,N combination. An identity for C42 after differential subtraction
could also supply the leading divergent test below.

## Leading matches

* ClockEndBalanceStationaryEnd. Rates.third_projection_raw now handles both charts. At positive or negative quarter speed or negative three quarters, subtract 3is C43 from C42 after the differential subtractions. X152/spin.md §5 gives the same non-oscillatory part for both, since the coefficients in order are D, −isD/3. In units n³/5 only (1−3s)l+9(s−1)m is left. The explicit residues are hypotheses. The first coefficient vanishes at the k² scale, the second wave is absent and the first is absent for divergent spin. Consumers Stationary.third_entries and Fast.direct_raw (ClockEndBalanceEdge) apply this to the original matches. For the recommended first test, this difference gives −2l=0 at positive quarter speed, which conflicts with N. The separate C42 equation there is 8l=9.
* ClockEndBalanceStationaryEnd. Stationary.negative_half_raw requires only the C42 coefficient 7a−36 at signed speed −1/2 in X152/fourier.md. Their F is −a since our clock is always positive. N+12in M gives 37a=36 here and already excludes negative unit speed. Consumer Stationary.negative_pilots. No Q4 calculation needed.

## Integer coefficients

* ClockEndBalanceDivergent. Fast.negative_raw, third_raw,
  second_integer and seven_raw. See X152/poles.md §3 and
  X152/slowjet.py. First try the negative orientation through order
  two in H = 1/k, with residual 552 n³, then the three positive
  cases through order three. Indicial.Branch.precision now excludes
  fractional terms up to the required order in all three cases with
  zero leading second pair. For 3/4 and 7/16, Indicial.Branch.absent
  also supplies the two missing pairs. This leaves the matched
  second case at 2/3, t²=−1/6 with a potential first input, and
  the integer projections and disk coefficients in all four cases.
  Consumer Fast.classify.
* ClockEndBalanceBounded. Stationary.half_four_raw, half_two_raw,
  three_quarters_raw and full_four_raw. See X152/poles.md §4 and
  X152/bounded.py. Start with the direct quartic in h⁵ C54 at h¹
  for h = 1/k² and r = 1/2. The remaining tests use the level-six
  pivots at h³. In half_two_raw the variable t is the unscaled spin
  residue n t₀. Consumers Stationary.half_quartics, full_quartic
  and classify. Calm.Precision now gives the O(1/K) bounds for tilt,
  speed and spin and for the derivative of the normalized second
  harmonic. At 3/4 the first two pairs are both absent.

No request here for the 6/5 lift, the slow-branch missing waves,
the full-speed first and third waves or the intermediate spin case.
The four reductions already queued as third and waves are just
kernel checks on the existing packed rows.
